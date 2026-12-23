#!/usr/bin/env bash
# Makes ~/.claude/skills, agents and scripts links to lvstack's folders (and CLAUDE.md a link to its file),
# so adding, editing or deleting anything there changes lvstack. Safe to re-run.
set -euo pipefail
shopt -s nullglob dotglob

ROOT="$(cd "$(dirname "$0")" && pwd)"
CLAUDE="${CLAUDE_DIR:-$HOME/.claude}"
BACKUP="$CLAUDE/lvstack-backup-$(date +%Y%m%d-%H%M%S)"

backup() {
  mkdir -p "$BACKUP"
  mv "$1" "$BACKUP/"
}

link_dir() {
  local src="$ROOT/$1" dst="$CLAUDE/$1"
  if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then return; fi
  if [ -L "$dst" ]; then rm "$dst"; fi
  if [ -d "$dst" ]; then
    # Anything already installed moves into lvstack, where git status shows it; name clashes go to the backup.
    for entry in "$dst"/*; do
      local name; name="$(basename "$entry")"
      if [ -L "$entry" ] && [ "$(readlink "$entry")" = "$src/$name" ]; then rm "$entry"
      elif [ -e "$src/$name" ] || [ -L "$src/$name" ]; then backup "$entry"
      else mv "$entry" "$src/"; fi
    done
    rmdir "$dst"
  fi
  ln -s "$src" "$dst"
  echo "linked $1"
}

if ! { [ -L "$CLAUDE/CLAUDE.md" ] && [ "$(readlink "$CLAUDE/CLAUDE.md")" = "$ROOT/CLAUDE.md" ]; }; then
  if [ -e "$CLAUDE/CLAUDE.md" ] || [ -L "$CLAUDE/CLAUDE.md" ]; then backup "$CLAUDE/CLAUDE.md"; fi
  ln -s "$ROOT/CLAUDE.md" "$CLAUDE/CLAUDE.md"
  echo "linked CLAUDE.md"
fi
for dir in skills agents scripts; do link_dir "$dir"; done

if [ -d "$BACKUP" ]; then echo "replaced files are in $BACKUP"; fi
