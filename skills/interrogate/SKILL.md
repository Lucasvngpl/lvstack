---
name: interrogate
description: "Adversaries try to break a change or a design, and only findings proven by a run survive. Use for /interrogate, \"adversarial review\", \"challenge this\", \"stress test this\", \"find blind spots\" or \"tear this apart\"."
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.
It runs three agents in full, so save it for risky changes, not every diff.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree.
Restate in your own words the user's goal and the problem the change solves, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

Spawn three adversaries in one message with the Agent tool: `subagent_type: "general-purpose"`, `isolation: "worktree"`, `run_in_background: true`.
Give one of them a different model from the other two (`model: "sonnet"` when you run on Opus or Fable), so they do not share blind spots.
A worktree starts from HEAD, so when the scope has uncommitted changes, save `git diff HEAD --binary` to a patch file and list the untracked files; tell each adversary to apply the patch and copy those files in first.
Give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

If an adversary returns nothing, go on with the others and say so.

## Verify

Rerun each finding's command yourself in that adversary's worktree. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.
Adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.
Once the findings are written down, remove the adversaries' worktrees (`git worktree remove --force <path>`).

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.

Source: pstack by poteto (MIT), github.com/cursor/plugins/tree/main/pstack/skills/interrogate. Adapted for Claude Code: the arena fan-out and verify steps it borrowed are written in, and Cursor model slugs are replaced.
