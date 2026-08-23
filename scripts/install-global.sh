#!/usr/bin/env bash

set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source_dir="$repo_root/skills"

# Each target: name:skills_dir:harness_marker_dir.
# The skills dir is created if needed; the target is skipped entirely
# when the marker dir is absent, meaning that harness is not installed.
targets=(
	"codex:${CODEX_HOME:-$HOME/.codex}/skills:${CODEX_HOME:-$HOME/.codex}"
	"claude:${CLAUDE_HOME:-$HOME/.claude}/skills:${CLAUDE_HOME:-$HOME/.claude}"
	"cursor:${CURSOR_HOME:-$HOME/.cursor}/skills:${CURSOR_HOME:-$HOME/.cursor}"
	"opencode:$HOME/.config/opencode/skills:$HOME/.config/opencode"
)

force_all="${FORCE_ALL:-0}"

for entry in "${targets[@]}"; do
	IFS=':' read -r name destination_dir marker_dir <<<"$entry"

	if [ "$force_all" != "1" ] && [ ! -d "$marker_dir" ]; then
		printf '%s\n' "Not installed, skipping: $name"
		continue
	fi

	mkdir -p "$destination_dir"

	for skill_file in "$source_dir"/*/SKILL.md; do
		[ -e "$skill_file" ] || continue

		skill_dir="$(dirname "$skill_file")"
		skill_name="$(basename "$skill_dir")"
		destination="$destination_dir/$skill_name"

		if [ -L "$destination" ]; then
			current_target="$(readlink "$destination")"
			if [ "$current_target" = "$skill_dir" ]; then
				printf '%s\n' "Already linked ($name): $skill_name"
				continue
			fi
			printf '%s\n' "Skipped ($name): $destination links elsewhere" >&2
			continue
		fi

		if [ -e "$destination" ]; then
			printf '%s\n' "Skipped ($name): $destination already exists" >&2
			continue
		fi

		ln -s "$skill_dir" "$destination"
		printf '%s\n' "Linked ($name): $skill_name"
	done
done
