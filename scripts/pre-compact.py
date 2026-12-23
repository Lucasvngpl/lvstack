#!/usr/bin/env python3
"""
PreCompact hook — injects working state into Claude's compaction summary.
No external dependencies. Exits 0 always (never blocks compaction).
"""
import json, sys, os, subprocess, glob
from datetime import datetime


def run(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.DEVNULL).strip()
    except:
        return ""


def get_todos():
    todos_dir = os.path.expanduser("~/.claude/todos")
    active = []
    try:
        for f in sorted(glob.glob(f"{todos_dir}/**/*.json", recursive=True), key=os.path.getmtime, reverse=True)[:3]:
            data = json.load(open(f))
            todos = data if isinstance(data, list) else data.get("todos", [])
            in_progress = [t.get("content", "") for t in todos if t.get("status") == "in_progress"]
            pending = [t.get("content", "") for t in todos if t.get("status") == "pending"]
            if in_progress or pending:
                active = in_progress + pending
                break
    except:
        pass
    return active


def main():
    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except:
        data = {}

    branch = run("git rev-parse --abbrev-ref HEAD 2>/dev/null || echo ''")
    modified = run("git status --short 2>/dev/null | head -10")
    last_commits = run("git log --oneline -3 2>/dev/null")
    todos = get_todos()

    parts = []
    if branch:
        parts.append(f"Current git branch: {branch}")
    if last_commits:
        parts.append(f"Recent commits:\n{last_commits}")
    if modified:
        parts.append(f"Modified files this session:\n{modified}")
    if todos:
        parts.append("Active/pending tasks:\n" + "\n".join(f"- {t}" for t in todos))

    instructions = (
        "IMPORTANT: When writing the compaction summary, explicitly preserve the following working state:\n\n"
        + "\n\n".join(parts)
        + "\n\nEnsure the summary mentions the current branch, in-progress tasks, and key files being edited."
    ) if parts else ""

    # Log the compaction event
    log_path = os.path.expanduser(
        "~/.claude/projects/-Users-Lucas-Side-Projects/memory/compact-log.md"
    )
    ts = datetime.now().strftime("%Y-%m-%d %H:%M")
    trigger = data.get("trigger", "unknown")
    log_entry = f"\n## {ts} (trigger: {trigger})\n"
    if branch:
        log_entry += f"- Branch: {branch}\n"
    if modified:
        log_entry += f"- Modified:\n```\n{modified}\n```\n"
    if todos:
        log_entry += "- Tasks: " + ", ".join(todos) + "\n"
    try:
        exists = os.path.exists(log_path)
        with open(log_path, "a") as f:
            if not exists:
                f.write("# Pre-Compact Log\n")
            f.write(log_entry)
    except:
        pass

    print(json.dumps({"additional_instructions": instructions}))
    sys.exit(0)


if __name__ == "__main__":
    main()
