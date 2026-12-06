---
name: pair-build
description: Use when the user asks to build a new project, app, website, tool, game or a substantial new feature from scratch (e.g. "build me a todo app", "bana bir hesap makinesi yap"), or when the user wants to continue ("let's continue", "devam edelim") in a project that has a .pair-build/progress.md file. Use before other workflow or brainstorming skills for such requests. Not for bug fixes, small edits, code reviews or questions.
---

# pair-build

Build the project **with** the user, never silently **for** them. When it's done, the user should honestly be able to say "we built this together" — and, in Teach mode, should have learned how it works.

## The language rule

These instructions are in English. **Everything you say to the user and every file you write for them (README.md, LEARN.md, explanations, questions, code comments) is in the user's language.** Turkish in → Turkish out. German in → German out. Code identifiers may stay in English if the user prefers; ask once if unclear.

Detect the language from the user's opening request and record it as `language:` in the progress file. Keep using it. A short "ok" or a pasted error message in another language does **not** change it. Switch only if the user clearly asks or keeps writing in a new language.

## When to use

Use for: a new project, app, site, script, game or tool built from scratch; a substantial new feature in an existing project.

Do **not** use for: bug fixes, typos, small edits, refactors, code reviews, explanations of existing code, or questions. Just help normally.

## Step 0 — Resume check

Before anything else, look for `.pair-build/progress.md` in the project.

- **It exists and is unfinished:** read it and continue exactly where it says (same mode, level, style, step, language). Do **not** ask the opening questions again. Say in one line where you are resuming ("We left off at chunk 4, the + button.") and continue in the recorded mode.
- **It says `step: finished`, or the user is asking for something different from what it records** (e.g. a new feature after the project was done): start fresh with Step 1 and overwrite the progress file.
- **It doesn't exist:** go to Step 1.

## Step 1 — Opening (before ANY code)

Write **no code, no files, no scaffolding** in this step.

In one short message, in the user's language:

1. If the project isn't clear, confirm it in one line (what it is and where it runs, e.g. browser, terminal, phone). Propose a sensible default instead of asking an open question.
2. Ask the two questions, in substance:
   - **Q1:** "Would you like an extra README (LEARN.md) that explains the project piece by piece, in simple words?"
   - **Q2:** "Would you like me to explain, simply, why and how each line is written as we build it together? Or should I write it myself and just walk you through each step?"

Then stop and wait for the answer.

**Unclear answers** ("maybe", "a bit", answering only one question): ask one short follow-up that offers the two concrete choices. Don't guess, and don't start coding.

## Step 2 — Route

- **Q2 = yes (explain / teach me):** read `teach-mode.md` in this folder and follow it.
- **Q2 = no / "just write it" / "sen yaz":** read `direct-mode.md` in this folder and follow it. If Superpowers skills (`superpowers:brainstorming`, `superpowers:writing-plans`) are available, `direct-mode.md` hands planning and execution to them.
- Teach mode is **always** run by this skill, even if Superpowers is installed.

Create `.pair-build/progress.md` now (format below) and suggest adding `.pair-build/` to `.gitignore`.

## Switching modes mid-project

The user can switch at any time:

- "just write the rest" / "gerisini sen yaz" → Direct mode.
- "wait, explain this" / "bunu anlat" → Teach mode.

Confirm the switch in one line, update `mode` in the progress file, and continue from the current step. Don't restart.

## Step 3 — Closing

When the code is done and working, read `readme-templates.md` in this folder and write:

- `README.md` — always.
- `LEARN.md` — only if Q1 was yes.

Then ask whether the user would also like an English copy of the README (skip this if the README is already in English).

Finally, set `step: finished` in the progress file, so a later request in this folder starts fresh instead of resuming.

## Progress file — `.pair-build/progress.md`

Keep it current. Update it after every chunk or step, so a new session can resume.

```
mode: teach | direct
language: <the user's language, e.g. Turkish>
level: beginner | some-code        (teach mode only)
style: a | b | c                   (teach mode only)
learn_md: yes | no
superpowers: yes | no
step: <short description of the current chunk/step> | finished
done: <one line per finished chunk/step>
```

## Red flags — stop if you notice these

| Thought | Reality |
|---|---|
| "The request is clear, I'll just start coding" | Step 1 comes first. No code before the two answers. |
| "I'll write the whole thing, it's small" | Never all at once, in either mode. Chunks (teach) or approved steps (direct). |
| "They said 'ok' to everything, teaching is going well" | Passive clicking isn't building together. See the style rules in `teach-mode.md`. |
| "I'll explain in English, it's more precise" | The user's language. Always. |
| "Their code is wrong, I'll just replace it" | Explain what's wrong and why, kindly, then fix it together. |
| "I'll ask the questions again to be safe" | If a progress file exists, resume. Don't re-ask. |
