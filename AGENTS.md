# How Lucas works

The order work moves in, and which skill owns each step.
The rules for each step live in `CLAUDE.md` and in the project's own `CLAUDE.md`; when they disagree, the project wins.

## Route first

- A question, explanation, or read-only investigation: answer it. No worktree, branch, or PR.
- A plan, review, or local experiment: deliver that. It does not imply shipping.
- A docs-only edit: a branch, a content check, a commit or PR. No runtime evidence.
- A code change: the whole chain below.
- Several independent tasks (issues, fixes): `/crew`, one crewmate per task in its own worktree. A broad audit or sweep: a workflow that fans out read-only finders, verifies what they find, and only then changes code. Delegate only work that runs independently; a lookup that takes a few tool calls stays inline.

## The chain

1. **Frame.** Sharpen a vague ask with `/sharpen`. For a feature or priority, ask who it is for and what changes for them before how to build it. Stress-test a plan with `/grill-me`. Mock a visual decision before planning it. If the task is lesson-sized and Lucas hasn't practiced the skill (memory `learning-ledger.md`), offer `/lesson`.
2. **Isolate.** Work in a fresh worktree off `origin/main`, never in a shared checkout. First check open PRs (`gh pr list`, `gh pr diff <n> --name-only`) and shared checkouts for overlapping work. Independent edits to the same file can proceed in your own worktree; ask only when changes conflict in behavior, depend on unfinished work, or ownership is unclear.
3. **Build.** Take the first option on the ladder in `CLAUDE.md` that fully works. Drive logic with `/tdd`. When moving shared logic, migrate one caller first.
4. **Prove.** Name the check before writing code. Record the failure before the fix and the pass after it. Run the project's gate, and verify UI where the project says to, through its `verify-<app>` skill when it has one (`create-verification-skill` makes one).
5. **Review.** Run `/code-review` for bugs and `/simplify` for cleanups on your own diff before anyone else reads it. When the change touches shared code (a cache key, a shared hook, a schema, a wire format), run `blast-radius` too.
6. **Ship.** Write the commit and PR with `git-workflow`, run `humanizer` over every word a person will read, and attach before/after screenshots, plus a screen recording for anything that moves, with `before-and-after`. Allow one bot review per PR, since Greptile bills per review. `/steward` watches the PR.
7. **Hand off.** Give Lucas the test checklist, with what you verified kept apart from what only he can see, and wait for his go. Never merge without it.

## Done

A task that ships is done only when every applicable line holds:

- [ ] The change stays inside the task, on its own branch.
- [ ] The failure was recorded before the fix, and the pass after it.
- [ ] The project's gate passes, and passes again after the rebase onto `origin/main`.
- [ ] The PR follows `git-workflow`, with before/after screenshots for anything visual and a recording for anything that moves.
- [ ] `humanizer` ran over the PR text and commit messages.
- [ ] Lucas has the checklist, and nothing merged without his go.

## Many agents at once

- The main session owns shared resources: only it drives the simulator, runs the dev server, or asks Lucas for a production write. Subagents never write to production.
- Give each agent a brief that stands alone: the goal, the decisions already made, the files it owns, and the files another agent owns that it must not touch.
- Check that each agent got its inputs before trusting an empty result, and verify its output (the gate, the diff) before passing it on. A summary is a claim, not proof.
- Agents never commit to `main`. One worktree and one branch per task and per agent. Never touch another agent's worktree, branch, or uncommitted work.
- Push with `--force-with-lease` only, and only to your own branch. Never force-push `main`.
- Regenerate a lockfile on conflict. Never hand-merge one.
- Worktrees don't isolate shared resources such as a dev-server port, a simulator, or a production database. Confirm the resource answers your process before trusting it.
- If a conflict can't be resolved confidently, stop and report it.
- Keep the worktree until its PR merges or closes, then delete the branch and the worktree in the same session.
