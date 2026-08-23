# timSkills

A collection of agent skills I want on every machine, available to every agent that reads a global skills dir.

## Layout

- `skills/<name>/SKILL.md` holds one skill per folder.
- `scripts/install-global.sh` symlinks every skill into the global skills dir of each supported harness:

  | Harness | Skills dir | Override |
  | --- | --- | --- |
  | Codex | `$CODEX_HOME/skills` | `CODEX_HOME` |
  | Claude Code | `~/.claude/skills` | `CLAUDE_HOME` |
  | Cursor | `~/.cursor/skills` | `CURSOR_HOME` |
  | OpenCode | `~/.config/opencode/skills` | none |

- `skills.json` is the registry. Every skill in `skills/` needs an entry there.
- `scripts/update-skills.py` re-downloads skills whose entry has a `repo`, and warns about any skill missing from the registry.

## Registry

A custom skill needs only:

```json
"unslop": { "origin": "custom" }
```

A skill from a git repo also records where it came from:

```json
"pdf": {
	"repo": "https://github.com/anthropics/skills",
	"ref": "main",
	"path": "skills/pdf"
}
```

An entry can also carry `patches`, applied after every sync so local tweaks survive upstream updates:

```json
"typescript-best-practices": {
	"repo": "https://github.com/cursor/plugins",
	"path": "pstack/skills/typescript-best-practices",
	"patches": [
		{ "find": "text to replace", "replace": "replacement" }
	]
}
```

Each patch targets files matching `file` (a glob under the skill folder, default `SKILL.md`) and fails the sync if `find` is no longer present, so drift from upstream is caught instead of silently skipped.

`ref` defaults to `main` and must be a branch or tag, not a commit SHA. `path` points at the folder holding `SKILL.md`; leave it out and the script finds it, failing if the repo holds more than one. A skill folder can hold anything: templates, scripts, MCP configs. Updates copy the whole folder, and the install script symlinks it, so supporting files reach every harness. `.DS_Store` files are stripped during sync.

Run `python3 scripts/update-skills.py` to pull the latest version of every external skill. The diff lands in git, so you review updates before committing them.

## Principles routing

The `principle-*` skills come from pstack and each carries `disable-model-invocation: true`, so harnesses that honor the flag never load them unprompted. The custom `principles` skill is the router: a one-line-trigger index in the style of poteto-mode's own index. The agent reads it, matches triggers against the task, and reads only the leaf `SKILL.md` files that apply. `typescript-best-practices` is deliberately left auto-invocable so it loads on any `.ts`/`.tsx` work without going through the index.

