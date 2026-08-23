#!/usr/bin/env python3
"""Sync skills from the repos listed in skills.json and audit coverage."""

import json
import subprocess
import sys
import tempfile
import shutil
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
registry_path = repo_root / "skills.json"
skills_dir = repo_root / "skills"


def fail(message):
	print(message, file=sys.stderr)
	sys.exit(1)


def run(command, cwd=None):
	result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
	if result.returncode != 0:
		fail(f"Command failed: {' '.join(command)}\n{result.stderr.strip()}")
	return result.stdout


def find_skill_dir(checkout, wanted_path):
	candidates = [checkout] if not wanted_path else [checkout / wanted_path]
	if not wanted_path:
		candidates = sorted(path.parent for path in checkout.rglob("SKILL.md"))
		candidates = [path for path in candidates if path != checkout]
		if not candidates:
			return None
		if len(candidates) > 1:
			names = ", ".join(str(path.relative_to(checkout)) for path in candidates)
			fail(f"Multiple SKILL.md found in repo, set \"path\": {names}")
		return candidates[0]
	if not (candidates[0] / "SKILL.md").is_file():
		return None
	return candidates[0]


def ignore_junk(directory, names):
	return [name for name in names if name == ".DS_Store"]


def apply_patches(name, entry):
	for index, patch in enumerate(entry.get("patches", [])):
		pattern = patch.get("file", "SKILL.md")
		matches = sorted(path for path in (skills_dir / name).rglob(pattern) if path.is_file())
		if not matches:
			fail(f"{name}: patch {index}: no file matches \"{pattern}\"")
		find = patch["find"]
		replace = patch["replace"]
		for path in matches:
			text = path.read_text()
			if find not in text:
				fail(f"{name}: patch {index}: text not found in {path.relative_to(skills_dir)}:\n{find}")
			path.write_text(text.replace(find, replace))


def sync(name, entry, work_root):
	repo = entry.get("repo")
	ref = entry.get("ref", "main")
	checkout = work_root / name

	run(["git", "clone", "--quiet", "--depth", "1", "--branch", ref, repo, str(checkout)])

	skill_dir = find_skill_dir(checkout, entry.get("path", ""))
	if skill_dir is None:
		fail(f"{name}: no SKILL.md at path \"{entry.get('path', '')}\" in {repo} ({ref})")

	destination = skills_dir / name
	staging = work_root / f"{name}.staging"
	shutil.copytree(skill_dir, staging, ignore=ignore_junk)
	if destination.exists():
		shutil.rmtree(destination)
	staging.replace(destination)
	apply_patches(name, entry)
	print(f"Updated: {name} <- {repo} ({ref})")


def main():
	if not registry_path.is_file():
		fail(f"Missing registry: {registry_path}")
	registry = json.loads(registry_path.read_text())

	local_skills = sorted(path.parent.name for path in skills_dir.glob("*/SKILL.md"))
	unregistered = [name for name in local_skills if name not in registry]
	for name in unregistered:
		print(f"Not registered, skipping update: {name}", file=sys.stderr)

	with tempfile.TemporaryDirectory(prefix="timskills-") as work:
		work_root = Path(work)
		for name, entry in registry.items():
			if entry.get("origin") == "custom":
				continue
			if "repo" not in entry:
				fail(f"{name}: entry needs either \"origin\": \"custom\" or \"repo\"")
			sync(name, entry, work_root)


if __name__ == "__main__":
	main()
