#!/usr/bin/env python3
"""Sync skills from the repos listed in skills.json, then check the skills folder.

Usage: update-skills.py [skill ...]   (no names: sync every external skill)
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
registry_path = repo_root / "skills.json"
skills_dir = repo_root / "skills"

CODEX_POLICY = "policy:\n  allow_implicit_invocation: false\n"


def fail(message):
	print(message, file=sys.stderr)
	sys.exit(1)


def run(command, cwd=None):
	result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
	if result.returncode != 0:
		fail(f"Command failed: {' '.join(command)}\n{result.stderr.strip()}")
	return result.stdout


def frontmatter(skill_md):
	text = skill_md.read_text()
	if not text.startswith("---\n"):
		return {}
	block = text[4:].split("\n---", 1)[0]
	fields = {}
	for line in block.splitlines():
		key, sep, value = line.partition(":")
		if sep and not line.startswith((" ", "\t")):
			fields[key.strip()] = value.strip().strip("\"'")
	return fields


def ignore_junk(directory, names):
	return [name for name in names if name == ".DS_Store"]


class Checkouts:
	"""One shallow clone per (repo, ref), shared by every entry that uses it."""

	def __init__(self, work_root):
		self.work_root = work_root
		self.paths = {}

	def get(self, repo, ref):
		key = (repo, ref)
		if key not in self.paths:
			path = self.work_root / f"checkout-{len(self.paths)}"
			run(["git", "clone", "--quiet", "--depth", "1", "--branch", ref, repo, str(path)])
			self.paths[key] = path
		return self.paths[key]


def find_skill_dir(name, checkout, wanted_path):
	if wanted_path:
		candidate = checkout / wanted_path
		if not (candidate / "SKILL.md").is_file():
			fail(f"{name}: no SKILL.md at \"{wanted_path}\"")
		return candidate
	candidates = sorted(path.parent for path in checkout.rglob("SKILL.md"))
	if len(candidates) != 1:
		names = ", ".join(str(path.relative_to(checkout)) for path in candidates) or "none"
		fail(f"{name}: set \"path\", the repo holds {len(candidates)} SKILL.md files: {names}")
	return candidates[0]


def sync_folder(name, entry, checkout):
	"""The whole skill folder comes from the repo."""
	source = find_skill_dir(name, checkout, entry.get("path", ""))
	staging = checkout.parent / f"{name}.staging"
	shutil.copytree(source, staging, ignore=ignore_junk)
	destination = skills_dir / name
	if destination.exists():
		shutil.rmtree(destination)
	staging.replace(destination)


def glob_regex(pattern):
	return re.compile("^" + re.escape(pattern).replace(r"\*", "([^/]+)") + "$")


def sync_files(name, entry, checkout):
	"""The skill folder is local; only the folders that `files` writes into come from the repo."""
	skill = skills_dir / name
	if not (skill / "SKILL.md").is_file():
		fail(f"{name}: a \"files\" entry needs a local skills/{name}/SKILL.md")
	plan = []
	for source_glob, target_glob in entry["files"].items():
		if source_glob.count("*") != 1 or target_glob.count("*") != 1:
			fail(f"{name}: \"{source_glob}\" and \"{target_glob}\" need exactly one * each")
		owned = Path(target_glob).parent
		if owned == Path("."):
			fail(f"{name}: \"{target_glob}\" must write into a subfolder, the skill root is local")
		regex = glob_regex(source_glob)
		matches = sorted(checkout.glob(source_glob))
		if not matches:
			fail(f"{name}: nothing in the repo matches \"{source_glob}\"")
		for source in matches:
			capture = regex.match(str(source.relative_to(checkout))).group(1)
			plan.append((owned, source, target_glob.replace("*", capture)))
	for owned in {owned for owned, _, _ in plan}:
		shutil.rmtree(skill / owned, ignore_errors=True)
	for _, source, target in plan:
		(skill / target).parent.mkdir(parents=True, exist_ok=True)
		shutil.copyfile(source, skill / target)


def apply_patches(name, entry):
	for index, patch in enumerate(entry.get("patches", [])):
		pattern = patch.get("file", "SKILL.md")
		matches = sorted(path for path in (skills_dir / name).glob(pattern) if path.is_file())
		if not matches:
			fail(f"{name}: patch {index}: no file matches \"{pattern}\"")
		for path in matches:
			text = path.read_text()
			if patch["find"] not in text:
				fail(f"{name}: patch {index}: text not found in {path.relative_to(skills_dir)}:\n{patch['find']}")
			path.write_text(text.replace(patch["find"], patch["replace"]))


def sync(name, entry, checkouts):
	repo = entry["repo"]
	ref = entry.get("ref", "main")
	checkout = checkouts.get(repo, ref)
	if "files" in entry:
		sync_files(name, entry, checkout)
	else:
		sync_folder(name, entry, checkout)
	apply_patches(name, entry)
	print(f"Updated: {name} <- {repo} ({ref})")


def add_codex_policy(skill):
	"""Codex ignores disable-model-invocation and reads agents/openai.yaml instead."""
	if frontmatter(skill / "SKILL.md").get("disable-model-invocation") != "true":
		return
	config = skill / "agents" / "openai.yaml"
	text = config.read_text() if config.is_file() else ""
	if "allow_implicit_invocation" in text:
		return
	config.parent.mkdir(exist_ok=True)
	config.write_text(text + ("\n" if text and not text.endswith("\n") else "") + CODEX_POLICY)


def check(registry):
	"""Problems that would make a skill load wrong, or not at all."""
	problems = []
	local = sorted(path.parent.name for path in skills_dir.glob("*/SKILL.md"))
	problems += [f"{name}: missing from skills.json" for name in local if name not in registry]
	problems += [f"{name}: in skills.json but skills/{name}/SKILL.md is missing" for name in registry if name not in local]
	for name in local:
		skill = skills_dir / name
		declared = frontmatter(skill / "SKILL.md").get("name")
		if declared != name:
			problems.append(f"{name}: SKILL.md says name: {declared}, the folder name must match")
		index = (skill / "SKILL.md").read_text()
		for linked in sorted(set(re.findall(r"\breferences/[\w./-]+\.md\b", index))):
			if not (skill / linked).is_file():
				problems.append(f"{name}: SKILL.md links {linked}, which does not exist")
		if "files" in registry.get(name, {}):
			for target_glob in registry[name]["files"].values():
				for path in sorted(skill.glob(target_glob)):
					relative = str(path.relative_to(skill))
					if relative not in index:
						problems.append(f"{name}: {relative} came from the repo but SKILL.md never links it")
	return problems


def main():
	registry = json.loads(registry_path.read_text())
	wanted = sys.argv[1:] or [name for name, entry in registry.items() if "repo" in entry]
	for name in wanted:
		entry = registry.get(name)
		if entry is None:
			fail(f"{name}: not in skills.json")
		if entry.get("origin") != "custom" and "repo" not in entry:
			fail(f"{name}: entry needs either \"origin\": \"custom\" or \"repo\"")

	with tempfile.TemporaryDirectory(prefix="timskills-") as work:
		checkouts = Checkouts(Path(work))
		for name in wanted:
			if "repo" in registry[name]:
				sync(name, registry[name], checkouts)

	for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
		add_codex_policy(skill_md.parent)

	problems = check(registry)
	for problem in problems:
		print(f"Check failed: {problem}", file=sys.stderr)
	if problems:
		sys.exit(1)


if __name__ == "__main__":
	main()
