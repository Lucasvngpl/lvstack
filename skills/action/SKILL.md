---
name: action
description: Tell Lucas exactly what HE needs to do next, in plain practical terms, with zero fluff. Use when he types /action or asks "what do you need from me", "what do I do now", "just tell me the steps".
---

Lucas wants only the actions that are his to take right now. Nothing else.

Output exactly this shape:

**Do this:**
1. One action per line, an imperative verb first ("Tap Continue", "Sign in as ...", "Reply yes/no").
2. Name the exact place (which app, window, screen, button) so he never has to search.
3. Say what he should see when it worked, in a few words, only if it's not obvious.

**Then tell me:** the one thing to report back (e.g. "done", a screenshot, "yes/no").

Rules:
- Big picture first only if a single line makes the steps make sense; otherwise skip it.
- No status recap, no explanation of why, no background, no options he didn't ask for.
- Plain words. No file paths, function names or jargon unless he must type or click them.
- If there's nothing for him to do, say "Nothing - I'm on it." and stop.
- If a step needs a decision, phrase it as a yes/no or a pick-one with your recommendation marked.
- Never include steps you can do yourself. Before writing the list, check each step against your own tools (simulator taps, deep links and screenshots, git, tests, read-only queries). If you can do it, do it now, or offer to in one line when it's risky or touches his data, and leave it off the list.
