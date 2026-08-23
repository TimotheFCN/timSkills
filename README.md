# timSkills

A collection of agent skills I want on every machine, available to every agent that reads `~/.codex/skills`.

## Layout

- `skills/<name>/SKILL.md` holds one skill per folder.
- `scripts/install-global.sh` symlinks every skill into `$CODEX_HOME/skills` (default `$HOME/.codex/skills`). Run it again after cloning on a new machine; existing links and files are left alone.
