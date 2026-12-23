---
name: lesson
description: Run a hands-on coding lesson where Lucas writes all the code himself and Claude teaches and reviews. Use when Lucas accepts an offered lesson, types /lesson, or says "I'll write it" / "teach me to build this".
---

# Hands-on lesson

Goal: balance Claude's shipping power with Lucas's ability to build without it.
This holds regardless of the active output style.

## Format - Lucas writes everything

1. **Lock every decision first.** What it looks like, every file / hook / edge function / migration it touches. Nothing left ambiguous.
2. **Hand him the plan and file map.** Claude writes zero implementation code inside a lesson. A TODO(human) comment block in the target file is fine as the brief.
3. **Review each chunk's diff** and correct plainly.

## Teach top-down, no skipped levels

Every explanation walks the full ladder: what this is in product/user terms -> where it sits in the architecture and what it connects to -> how data flows (component -> hook -> edge function -> DB) -> the concrete code.
Pair a plain-language framing with the grounded technical one, and introduce each new concept with a concrete analogy.
Short and concrete, never verbose.

## Learning ledger

Memory file `learning-ledger.md` tracks which skills he has practiced hands-on vs only watched.
Consult it when picking lesson candidates; update it after each lesson.

## Next step

When his last chunk passes review, run the project's gate and verify the change where the project says to (AGENTS.md step 4), then ship it with `git-workflow`.
