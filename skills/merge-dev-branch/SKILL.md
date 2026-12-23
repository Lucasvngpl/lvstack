---
name: merge-dev-branch
description: Merge new commits from the dev branch (origin/dev-branch by default) into the current working branch, but only when the merge is clean. Use when the user wants to sync, catch up, or pull dev-branch into the current branch, asks to "merge dev into this branch", or types /merge-dev-branch. Stops on a dirty working tree and shows conflicting files + asks before doing anything destructive on conflict.
---

# Merge dev-branch into the working branch

Brings the current branch up to date with `dev-branch` when it's behind, merging
only if the merge is clean. On conflict it surfaces the affected files and asks
the user how to proceed — it never silently leaves a half-merged tree.

Default source branch is `dev-branch` (read from `origin` after a fetch). If the
user names a different branch, use that instead.

## Workflow (run as a TodoWrite checklist)

Run each step and stop the moment a guard trips — report and do not continue.

### 1. Confirm repo + capture branches
```bash
git rev-parse --is-inside-work-tree   # must be true
WORKING=$(git branch --show-current)   # the branch we merge INTO
```
If `WORKING` is empty (detached HEAD) or equals `dev-branch`, stop: there's
nothing to merge into. Report why.

### 2. Guard: dirty working tree
```bash
git status --porcelain
```
If this prints anything, STOP. Do not merge. Tell the user to commit or stash
first (merging now would tangle unrelated changes into the merge). Quote the
dirty files.

### 3. Fetch the latest dev-branch
```bash
git fetch origin dev-branch
```
This also updates the `origin/dev-branch` remote-tracking ref used below.

### 4. Is dev-branch actually ahead?
```bash
git rev-list --count HEAD..origin/dev-branch   # commits in dev not yet in WORKING
```
If `0`, STOP: the working branch already has everything from dev-branch. Report
"up to date" and finish. Otherwise show what's incoming:
```bash
git log --oneline HEAD..origin/dev-branch
```

### 5. Attempt the merge
The tree is clean (step 2), so a real merge is fully reversible with
`git merge --abort`. Attempt it directly:
```bash
git merge --no-edit origin/dev-branch
```
- Exit 0 → CLEAN. The merge committed (or fast-forwarded). Report the result:
  the commit count merged and whether it was a fast-forward or a merge commit.
  Done.
- Non-zero → CONFLICT. The working tree now holds conflict markers. Go to step 6.
  Do NOT auto-resolve and do NOT auto-abort yet.

### 6. On conflict: show files, then ask
List the conflicting files first (the user asked to see these before deciding):
```bash
git diff --name-only --diff-filter=U
```
Show that list to the user, then use the AskUserQuestion tool to decide what to
do. The merge is currently paused mid-conflict, so the options are:

- "Abort and restore my branch" (recommended) → run `git merge --abort`. The
  working branch returns to exactly its pre-merge state.
- "Keep the conflicts so I can resolve them now" → leave the tree as-is; offer
  to help resolve the listed files. Do not commit until the user confirms.

Follow whichever the user picks. If they abort, confirm the branch is clean
again with `git status`.

## Notes
- Never run with a dirty tree (step 2 enforces this).
- The merge in step 5 is the only state-changing command on a clean path; it is
  reversible until committed-clean or until the user accepts a conflict resolution.
- If `origin/dev-branch` doesn't exist (e.g. a repo without that branch), report
  it and ask the user for the correct integration branch name rather than guessing.
