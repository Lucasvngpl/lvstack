#!/usr/bin/env bash
# SessionEnd hook: commit and push any lvstack changes so GitHub matches ~/.claude.
# Never blocks a session: a git lock from a parallel session or no network just waits for the next run.
cd "$HOME/lvstack" 2>/dev/null || exit 0
[ -z "$(git status --porcelain)" ] && exit 0
git add -A 2>/dev/null || exit 0
files="$(git diff --cached --name-only | head -8 | tr '\n' ' ')"
git commit -q -m "chore: sync from a Claude Code session" -m "Changed: $files" 2>/dev/null || exit 0
git push -q 2>/dev/null || true
exit 0
