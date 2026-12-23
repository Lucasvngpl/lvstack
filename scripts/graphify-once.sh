#!/bin/bash
# Run graphify's PreToolUse nudge once per session per mode (search|read) instead of on
# every Read/Bash call - the repeated "MANDATORY" text cost ~5-9k tokens a long session.
input=$(cat)
sid=$(printf '%s' "$input" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("session_id","nosession"))' 2>/dev/null)
marker="${TMPDIR:-/tmp}/graphify-nudged-${sid}-$1"
[ -e "$marker" ] && exit 0
touch "$marker"
printf '%s' "$input" | /Users/Lucas/.local/bin/graphify hook-guard "$1"
