#!/usr/bin/env bash

set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source_dir="$repo_root/skills"
codex_dir="${CODEX_HOME:-$HOME/.codex}"
destination_dir="$codex_dir/skills"

mkdir -p "$destination_dir"

for skill_file in "$source_dir"/*/SKILL.md; do
	[ -e "$skill_file" ] || continue

	skill_dir="$(dirname "$skill_file")"
	skill_name="$(basename "$skill_dir")"
	destination="$destination_dir/$skill_name"

	if [ -L "$destination" ]; then
		current_target="$(readlink "$destination")"
		if [ "$current_target" = "$skill_dir" ]; then
			printf '%s\n' "Already linked: $skill_name"
			continue
		fi
		printf '%s\n' "Skipped $skill_name: $destination links elsewhere" >&2
		continue
	fi

	if [ -e "$destination" ]; then
		printf '%s\n' "Skipped $skill_name: $destination already exists" >&2
		continue
	fi

	ln -s "$skill_dir" "$destination"
	printf '%s\n' "Linked: $skill_name"
done
