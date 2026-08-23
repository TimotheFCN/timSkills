# timSkills

A collection of agent skills I want on every machine, available to every agent that reads `~/.codex/skills`.

## Layout

- `skills/<name>/SKILL.md` holds one skill per folder.
- `scripts/install-global.sh` symlinks every skill into the global skills dir of each supported harness:

  | Harness | Skills dir | Override |
  | --- | --- | --- |
  | Codex | `$CODEX_HOME/skills` | `CODEX_HOME` |
  | Claude Code | `~/.claude/skills` | `CLAUDE_HOME` |
  | Cursor | `~/.cursor/skills` | `CURSOR_HOME` |
  | OpenCode | `~/.config/opencode/skills` | none |

Run the script after cloning on a new machine. It skips a harness when its config dir is missing, so you only need the tools you actually use. Set `FORCE_ALL=1` to link anyway. Existing links and files are left alone.
