#!/usr/bin/env bash
# Symlink every skill in this repo into the global skills folders, and remove
# links this repo made that no longer belong. Safe to rerun. Works with the
# bash 3.2 and BSD tools that macOS ships.
#
#   ~/.claude/skills   Claude Code (CLAUDE_CONFIG_DIR overrides ~/.claude)
#   ~/.agents/skills   Codex, Cursor and OpenCode all read this one
#
# A folder is used only when its harness is installed. FORCE_ALL=1 uses both.

set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source_dir="$repo_root/skills"
config_home="${XDG_CONFIG_HOME:-$HOME/.config}"
claude_home="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
codex_home="${CODEX_HOME:-$HOME/.codex}"
force_all="${FORCE_ALL:-0}"

claude_dir="$claude_home/skills"
shared_dir="$HOME/.agents/skills"
# Folders older versions of this script linked into. Cursor and OpenCode also
# read ~/.claude/skills, so links left here would show every skill twice.
legacy_dirs="$codex_home/skills
$HOME/.cursor/skills
$config_home/opencode/skills"

targets=""
if [ "$force_all" = "1" ] || [ -d "$claude_home" ]; then
	targets="$claude_dir"
fi
if [ "$force_all" = "1" ] || [ -d "$codex_home" ] || [ -d "$HOME/.cursor" ] ||
	[ -d "$config_home/opencode" ] || [ -d "$HOME/.agents" ]; then
	targets="$targets
$shared_dir"
fi
if [ -z "$targets" ]; then
	echo "No supported harness found (Claude Code, Codex, Cursor, OpenCode). Set FORCE_ALL=1 to link anyway." >&2
	exit 1
fi

is_target() {
	printf '%s\n' "$targets" | grep -Fqx -- "$1"
}

# Remove links into this repo that point at a deleted skill, or that sit in a
# folder this script no longer links into. Links made by anything else stay.
prune() {
	dir="$1"
	[ -d "$dir" ] || return 0
	for link in "$dir"/* "$dir"/.[!.]*; do
		[ -L "$link" ] || continue
		target="$(readlink "$link")"
		case "$target" in
			"$source_dir"/*) ;;
			*) continue ;;
		esac
		if [ ! -e "$link" ] || ! is_target "$dir"; then
			rm "$link"
			echo "Removed: $link"
		fi
	done
}

link_all() {
	dir="$1"
	mkdir -p "$dir"
	for skill_file in "$source_dir"/*/SKILL.md; do
		[ -e "$skill_file" ] || continue
		skill_dir="${skill_file%/SKILL.md}"
		destination="$dir/${skill_dir##*/}"
		if [ -L "$destination" ]; then
			current="$(readlink "$destination")"
			if [ "$current" != "$skill_dir" ] && [ "$current" != "$skill_dir/" ]; then
				echo "Skipped: $destination links to $current" >&2
			fi
			continue
		fi
		if [ -e "$destination" ]; then
			echo "Skipped: $destination exists and is not a link" >&2
			continue
		fi
		ln -s "$skill_dir" "$destination"
		echo "Linked: $destination"
	done
}

printf '%s\n' "$targets" | while IFS= read -r dir; do
	[ -n "$dir" ] && link_all "$dir"
done
printf '%s\n%s\n' "$targets" "$legacy_dirs" | while IFS= read -r dir; do
	[ -n "$dir" ] && prune "$dir"
done
exit 0
