# timSkills

Agent skills I want on every machine, for every harness that reads a global skills folder. The scripts run on macOS and Linux with the stock `bash`, `git` and `python3`.

## Skills

| Skill | Loads | Source |
| --- | --- | --- |
| `principles` | Automatically, at the start of engineering work | Index is mine, `references/` comes from [pstack](https://github.com/cursor/plugins/tree/main/pstack) |
| `typescript-best-practices` | Automatically, when working on `.ts`, `.tsx` or `.svelte` files | pstack, patched |
| `unslop-text` | Only when called: `/unslop-text` in Claude Code, `$unslop-text` in Codex | pstack, renamed |
| `ui-design` | Automatically, when building, reviewing or animating a web UI, or when asked to audit or unslop one | Mine, from 13 frontend design reels (see `skills/ui-design/SOURCES.md`) |

## Using `ui-design`

It loads on its own for UI work. To clean up an existing frontend, ask for an audit ("audit the UI in `apps/web` against ui-design") or call it directly: `/ui-design audit apps/web` in Claude Code, `$ui-design` in Codex. The audit maps the design system, runs `scripts/scan.py` for leads, fixes tokens and shared components first, and asks before touching brand fonts, colors or marketing copy.

## Install

```sh
scripts/install-global.sh
```

The script symlinks each folder in `skills/` into two places:

| Folder | Read by | Override |
| --- | --- | --- |
| `~/.claude/skills` | Claude Code | `CLAUDE_CONFIG_DIR` |
| `~/.agents/skills` | Codex, Cursor, OpenCode | none |

It uses a folder only when one of its harnesses is installed; `FORCE_ALL=1` uses both. Each run also removes links into this repo that point at a deleted skill, and links that older versions of the script left in `~/.codex/skills`, `~/.cursor/skills` and `~/.config/opencode/skills`. Cursor and OpenCode read `~/.claude/skills` as well, so those old links made every skill show up twice. Links the script did not make stay untouched. Rerun it after pulling.

## Updating from upstream

```sh
python3 scripts/update-skills.py           # every external skill
python3 scripts/update-skills.py principles  # just one
```

Each repo is cloned once per run. The diff lands in git, so review it before committing.

`skills.json` registers every folder in `skills/`. There are three kinds of entry.

A custom skill, which the script never touches:

```json
"my-skill": { "origin": "custom" }
```

A skill copied whole from a repo. `ref` defaults to `main` and must be a branch or tag. `path` is the folder that holds `SKILL.md`; leave it out when the repo holds only one skill:

```json
"pdf": { "repo": "https://github.com/anthropics/skills", "ref": "main", "path": "skills/pdf" }
```

A local skill that pulls some of its files from a repo. `SKILL.md` stays yours. Each `files` pair maps a repo glob to a target, and the one `*` in each carries over. The folders the targets write into (`references/` here) belong to the sync and are emptied before each copy, so a file deleted upstream disappears here too:

```json
"principles": {
	"repo": "https://github.com/cursor/plugins",
	"files": { "pstack/skills/principle-*/SKILL.md": "references/*.md" }
}
```

Repo entries can carry `patches`, applied after every sync so local changes survive updates. A patch edits the files matching `file` (a glob under the skill folder, default `SKILL.md`), and fails the sync when `find` is gone, so upstream drift gets caught instead of silently dropped:

```json
"patches": [{ "find": "name: unslop\n", "replace": "name: unslop-text\n" }]
```

After syncing, the script:

- writes `agents/openai.yaml` with `allow_implicit_invocation: false` for every skill whose `SKILL.md` sets `disable-model-invocation: true`. Claude Code and Cursor read the frontmatter flag, Codex reads only this file.
- fails if a folder is missing from `skills.json` or the reverse, if a `SKILL.md` `name` differs from its folder name, if `SKILL.md` links a `references/*.md` file that does not exist, or if a `files` entry brought in a file that `SKILL.md` never links. A principle added upstream fails here until it gets an index line.

## Why one `principles` skill

Upstream ships each principle as its own skill with `disable-model-invocation: true`. Codex ignores that flag, so every principle description sat in its context on every task, and each one cluttered the slash menu in the other harnesses. Here they are reference files behind one index skill. The agent sees one short description, reads the index when engineering work starts, and opens only the references whose trigger matches. This is the progressive disclosure layout the Agent Skills format recommends, and it behaves the same in every harness.
