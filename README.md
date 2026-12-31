# lvstack

How Lucas works with coding agents: his global `CLAUDE.md`, the workflow in [`AGENTS.md`](AGENTS.md), and the skills, agent, and hooks he uses in every project.
Project-specific rules stay in each project's repo (Pilot's skills live in the Pilot repo).

## The workflow

[`AGENTS.md`](AGENTS.md) routes each task by type, then runs the chain: frame, isolate, build, prove, review, ship, hand off.
Each step names the skill that owns it, and a Done list holds the pass conditions.
`CLAUDE.md` imports it, so every session in every project loads it.

## Three kinds of skill

From Anthropic's "Building verification loops in Claude Code with skills":

- **Standalone:** you call it on purpose, like `/action`, `/lesson`, `/sharpen`, `/grill-me`, or `before-and-after`.
- **Embedded:** it fires on its own when its moment comes. `humanizer` and `git-workflow` trigger from their descriptions whenever text for people or a commit is being written. Hooks are the strict version: `scripts/pre-compact.py` and `scripts/lvstack-sync.sh` here, and Pilot's prod-write guard.
- **Chained:** one step hands off to the next. That chain is `AGENTS.md`.

## Install

```bash
git clone git@github.com:Lucasvngpl/lvstack.git ~/lvstack
~/lvstack/install.sh
```

`install.sh` makes `~/.claude/skills`, `~/.claude/agents` and `~/.claude/scripts` links to this repo's folders, and `~/.claude/CLAUDE.md` a link to this repo's file.
Adding, editing or deleting a skill through `~/.claude` therefore changes lvstack, and `git status` shows it.
Skills already installed on the machine move into `skills/`; name clashes and an old `CLAUDE.md` go to `~/.claude/lvstack-backup-<date>/`. It is safe to re-run.
The tool-managed `graphify` skill and Pilot's `script` link sit in `skills/` but are gitignored.
`CLAUDE.md` imports `@~/lvstack/AGENTS.md`, so clone to `~/lvstack`.
The hook scripts still need their entries in `~/.claude/settings.json`: `PreCompact` runs `scripts/pre-compact.py`, `PreToolUse` runs `scripts/graphify-once.sh`, and `SessionEnd` runs `scripts/lvstack-sync.sh`, which commits and pushes any lvstack change when a session ends.

## Skills

His own:

| Skill | What it does |
|---|---|
| `action` | Only the steps that are Lucas's to take right now. |
| `crew` | Runs several tasks in parallel, one crewmate per task in its own worktree (adapted from the firstmate model). |
| `edit` | Edits his talking-head, voiceover and mixed reels in the Edits app, in one default style (screen cards over his face or B-roll); its reference also holds the @lvhacks carousel look and the rules for series parts (relatable first). |
| `git-workflow` | Commit message, PR title, PR scope, and PR description rules, with a short code lesson at the bottom of each PR. |
| `lesson` | A hands-on lesson where Lucas writes all the code. |
| `pitch` | Drafts and coaches spoken pitches in his delivery style. |

Vendored, each with its license in its folder:

| Skill | Upstream | License | Local changes |
|---|---|---|---|
| `before-and-after` | [vercel-labs/before-and-after](https://github.com/vercel-labs/before-and-after) | PolyForm Shield 1.0.0 | Install-path and native-capture note |
| `clarity` | Addy Osmani | MIT | |
| `correct`, `interrogate`, `reframe`, `sharpen` | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills) by Lauren Tan | MIT | |
| `blast-radius`, `create-verification-skill` | [pstack](https://github.com/cursor/plugins/tree/main/pstack/skills) by Lauren Tan | MIT | Model-invocable; `humanizer` for `unslop`, `.claude/skills` for `.cursor/skills`, missing pstack skills (`arena`, `maintain-verification-skill`) dropped |
| `emil-design-eng`, `find-animation-opportunities` | Emil Kowalski | MIT | |
| `grill-me`, `tdd`, `improve-codebase-architecture` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | Older copies; upstream has moved on |
| `humanizer` | Siqi Chen ([blader/humanizer](https://github.com/blader/humanizer)) | MIT | v3.1: unslop rules from pstack (§3 metaphor nouns, §26-§28) |
| `write-a-skill` | Unverified, likely an older mattpocock/skills | | Verify before publishing |

Gitignored: `graphify` (kept current by its own tool) and Pilot's `script` (a link into the Pilot repo).

## Adding a skill

1. Create `skills/<kebab-name>/SKILL.md` with `name` and a `description` that leads with when to use it.
2. It is live at once, since `~/.claude/skills` is this folder.
3. If it is vendored, add its `LICENSE` and a row to the table above.
4. If it belongs in the chain, name it in the right step of `AGENTS.md`.
