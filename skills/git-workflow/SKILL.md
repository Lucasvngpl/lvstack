---
name: git-workflow
description: Lucas's rules for commit messages, PR titles, PR scope, and PR descriptions. Use whenever writing a commit message or opening or editing a pull request - git commit, gh pr create, gh pr edit, /commit, /commit-push-pr, "open a PR", "write the PR description", or deciding how to split work into PRs.
---

# Titles

Commit subjects and PR titles follow the repo first.
Read recent ones (`git log --format=%s -20`, `gh pr list --state all`) and match their casing, prefix, and voice.

Only when the repo has no clear convention, use `type(scope): summary`, per the [react-spectrum naming guide](https://github.com/adobe/react-spectrum/wiki/Pull-Request-Naming-Guide).

- `type` is required and lowercase:
  - `fix` - a bug fix
  - `feat` - a new feature
  - `build` - the build system or process
  - `chore` - misc changes that don't affect what the code means
  - `docs` - documentation only
  - `test` - adding or fixing tests
  - `refactor` - neither fixes a bug nor adds a feature
  - `ci` - CI config
  - `localize` - translations and localization
  - `bump` - a dependency version bump
  - `revert` - undoing a previous commit
- `(scope)` is optional.
  It is a noun naming the affected area, like `fix(nav)` or `feat(canvas)`.
  Reuse a scope from recent titles before inventing one.
  Never use an issue number as the scope.
- `summary` is lowercase and imperative.

Every title, whatever the convention:

- Says what the change does, not which area it touches.
- Aims for 50 characters in total.
  The hard cap is 72.
- Is never vague: no "fix bug", "bug fix", "bunch of fixes", "update files", "update code", or "fix issue".

| Bad | Good |
|---|---|
| `fix bug` | `fix: correct off-by-one error in pagination` |
| `update CSS` | `fix(css): refine grid layout on phones` |
| `update code` | `refactor: extract auth middleware` |

A GitHub issue number (`#123`) never goes in a title.
It goes in the PR description as `Closes #123`, because GitHub only links and auto-closes issues from the description or a commit message.
A Linear ID prefix (`UQW-397: ...`) is fine where the repo already uses one, since Linear links from the title and branch.

# Commits

- The subject follows the title rules above.
- Add a body only when the subject leaves the reason unclear.
  The body says why, because the diff already shows what.
- Never add an agent as co-author.

# PR scope

- One concern per PR.
  Split by what a reviewer has to think about, and say which fixes group together and why.
- Tiny additive changes with no logic change can share a PR, like metadata plus image attributes.
  Anything that needs visual review gets its own PR.
  Anything that touches input validation or a public endpoint gets its own PR.
- A large PR is fine when every change serves the one concern.
- Follow-up iterations on the same concern go into the same open PR.
  Don't stack a second PR on top of it unless Lucas asks.
- Propose a split before opening, without waiting to be told.
  Park the full work on a local branch, open the scoped PR, and say where the remaining pieces went.

A mixed PR makes the reviewer hold unrelated context at once and blocks the safe fixes behind the risky ones.

# PR description

Four sections, in this order, then a code lesson at the bottom in Lucas's own repos.
Nothing else.
The same four work for a one-line fix and a multi-file feature.
The lists inside them grow, but the section count never does.

## Why

Carries the weight.
In order:

1. One line naming the problem or need in the terms a person feels it - a bug symptom, a missing capability, a slow path, a maintenance cost.
2. `To see it:` plus concrete steps showing the current behavior - the bug, the gap, or the old flow.
3. A screenshot of the current state, if anything is visual.
4. Raw evidence in fenced blocks - terminal output with the `$` prompt, or the offending code/HTML.
5. Optional: one line scoping blast radius ("Nothing on the site itself is broken. Only crawlers read these tags.").
6. Optional: `Closes #N`, plus links to related issues, PRs, or docs.

## What

What changed and its size.
One or two sentences for a small PR.
For a bigger PR, a short bullet list, one line per distinct change, ordered by importance.
No mechanism.
Add a short "since..." clause only when a bullet's reason isn't already in Why.

Optional last line: `Out of scope: ...`, only for something a reviewer would otherwise expect in this PR.

## How To Test

The commands, in a fenced block.
For a bigger PR, separate scenarios with `#` comment lines inside the block.

Text outside the block is allowed for one thing only: QA steps a command cannot express, where a human has to look at something and judge it.
Examples are visual checks, interaction feel, or an OS setting to toggle.
Write them as a numbered list between the fenced blocks, one line each, and say what a pass and a failure look like.
Anything a command can assert stays a command.

## Screenshots

The images - before and after for a visual change - or one line saying there is no visual change.

## Code lesson

Only in Lucas's own repos, and only when the PR changes code he will review.
He reads these PRs to learn, so the last section teaches him one piece of the diff.

- Pick the one snippet that carries the change, 5 to 15 lines, copied from the diff as it is.
  Skip setup, styles and imports here. The import goes in "Where it's used" below.
- Open with **The big picture**: what the user sees, what problem this code solves, and one everyday comparison, before any code.
  Assume almost no background: he may not know what a function, an object, a type, a component or a prop is doing here, so say it in a sentence when the snippet uses one (Lucas, 2026-12-28, asked twice).
- Number the critical lines with trailing `// 1` comments, five at most.
  Below the block, give each number one or two plain sentences: what the line does, and what would break or be lost without it.
- Cover how the code works and the TypeScript in it (a generic, narrowing, a union, `readonly`, inference).
  Say what a line does in plain words first, then name the term.
  Explain every symbol a beginner may not know (`?.`, `??`, `...`, `<T>`).
- Then add **Where it's used**: a second, small snippet of 2 to 6 lines from the file that uses this code, with the file path above it (Lucas, 2026-12-31).
  Show the `import` line and the line that calls or renders it, copied as they are, with `// ...` where lines are skipped.
  Say in one or two plain sentences what the import does and when that line runs.
  If the function is only used in its own file, show that call and say so, then show where the component or function around it is imported.
- Add one **In React terms** line that ties the snippet to what the component does with it.
- End with one question about the snippet and its answer right below, in plain view.
  Never hide the answer in `<details>` (Lucas, 2026-12-28).
- Aim for 250 to 400 words. Longer is fine when it buys clarity. "Where it's used" is the only second snippet.
  If it runs over, pick a smaller snippet.
- Check the project memory `learning-ledger.md` first.
  Prefer what he has only observed, don't repeat a lesson listed under "Taught in PRs", and add a line there afterwards.
- Leave the section out when the diff has nothing worth teaching (docs, config, copy, a version bump).

---

# Hard rules

- **Never add any other section.** The code lesson is the only extra one.
  No Notes, Caveats, Background, Alternatives, or Follow-ups.
  A bigger PR does not earn an extra section, it earns longer lists inside the four.
- **No attribution footer.**
  No "Generated with Claude Code" line or any other agent credit.
- Known limitations, pre-existing warnings, asset-quality concerns, follow-up ideas, and post-merge steps (cache re-scraping, manual verification) go to Lucas in chat, never in the PR.
  The one exception is the `Out of scope:` line in What.
- **No prose in How To Test**, with one exception: QA steps that need a human to look and judge.
  Those go in a numbered list, one line each, naming the pass and the fail.
  Everything else stays inside the fenced block, where `#` comment lines may label scenarios.
  Never explain what output means or why a value looks odd.
- Delete any sentence that narrates what the adjacent code block already shows.
- Short sentences, minimal words.
  No em-dash, no semicolons.

# Screenshots

Attach images and recordings with the `before-and-after` skill (`gh pr edit --attach`, gh 2.99+).
Write the PR body with an empty `<!-- before-and-after:start -->` / `<!-- before-and-after:end -->` pair under `## Screenshots`, so the formatter fills that spot; this placement overrides the skill's "near the top" guidance.
Keep captures in the scratchpad, never in the repo.
After publishing, open the PR and confirm every image renders.

When the symptom lives behind a login (LinkedIn, Slack, an internal dashboard), ask Lucas to capture the real thing.
Do not substitute a mechanism screenshot for a symptom screenshot.

# Template

````
Title: <repo convention, else type(scope): summary>

## Why

<one line: the problem or need>

To see it: <steps showing current behavior>

<screenshot>

```bash
$ <command>
<output>
```

<optional: Closes #N, related links>

## What

<one or two sentences, or a short bullet list for a bigger PR>

<optional: Out of scope: ...>

## How To Test

```bash
# <scenario label, only if there is more than one>
<commands>
```

<numbered QA steps, only for checks a human must eyeball. Otherwise omit.>

```bash
<remaining commands, if the QA steps split them>
```

## Screenshots

<images, or "No visual change to the site.">
````

# Example

A real PR written to these rules.

````
Title: fix(css): stop preloading unused CSS and fonts

## Why

Every main-site page logs Chrome "preloaded but not used" warnings for CSS and a font it never uses.

To see it: on `main`, run `pnpm build && pnpm start`, open `/` in a fresh incognito window with DevTools open, wait 5 seconds, then scroll to the bottom.

```
[warn] The resource http://localhost:3100/_next/static/chunks/27ef15d881672a64.css was preloaded using link preload but not used within a few seconds from the window's load event.
[warn] The resource http://localhost:3100/_next/static/media/c47649aa31f9e140-s.p.7e59dfd6.woff2 was preloaded using link preload but not used within a few seconds from the window's load event.
```

Nothing renders wrong. It is console noise plus speculative downloads on every main-site page.

Related: https://github.com/vercel/next.js/discussions/49607

## What

- Pull `about.css`, `growth-studio.css` and the lightbox CSS into `globals.css` with `@import`, instead of importing them per route.
- Move the Hanken Grotesk font to the root layout with `preload: false`, since only Growth Studio uses it.
- Add a lint rule that blocks CSS and `next/font` imports outside the root layout.

## How To Test

```bash
pnpm lint
pnpm build && pnpm start
```

1. Open `/`, `/programs` and `/growth-studio` each in a fresh incognito window, scroll to the bottom, and wait 5 seconds. Pass: the console is empty. Fail: any "preloaded using link preload" warning.
2. On `/events`, click an event photo. Pass: the lightbox opens full screen on a dark backdrop. Fail: unstyled images in the page flow.

## Screenshots

No visual change to the site.
````

# Next step

Once the PR is open: if anything is visual, attach before/after screenshots, plus a recording for anything that moves, with `before-and-after`.
Then hand Lucas the test checklist (AGENTS.md step 7) and tell him he can type `/steward` to have the PR watched.
