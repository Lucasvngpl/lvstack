#!/usr/bin/env bash
# Links lvstack into ~/.claude so there is one copy of every file and edits land in the repo.
# Safe to re-run: correct links are left alone, and anything it replaces moves to a dated backup.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
CLAUDE="${CLAUDE_DIR:-$HOME/.claude}"
BACKUP="$CLAUDE/lvstack-backup-$(date +%Y%m%d-%H%M%S)"

link() {
  local src="$1" dst="$2" rel="${2#"$CLAUDE"/}"
  if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then return; fi
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    mkdir -p "$(dirname "$BACKUP/$rel")"
    mv "$dst" "$BACKUP/$rel"
  fi
  mkdir -p "$(dirname "$dst")"
  ln -s "$src" "$dst"
  echo "linked $rel"
}

link "$ROOT/CLAUDE.md" "$CLAUDE/CLAUDE.md"
for dir in "$ROOT"/skills/*/; do
  name="$(basename "$dir")"
  link "$ROOT/skills/$name" "$CLAUDE/skills/$name"
done
for file in "$ROOT"/agents/* "$ROOT"/scripts/*; do
  link "$file" "$CLAUDE/$(basename "$(dirname "$file")")/$(basename "$file")"
done

if [ -d "$BACKUP" ]; then echo "replaced files are in $BACKUP"; fi
