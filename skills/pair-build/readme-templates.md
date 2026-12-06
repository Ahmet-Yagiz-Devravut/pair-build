# README templates

Write both files **in the user's language**: the headings below are English placeholders, so translate them. Base everything on the real code. Don't invent features, commands or screenshots.

## Before writing: existing files

- **README.md already exists** (e.g. the user wrote one before we started, or this was a new feature in an existing project): **do not overwrite it.** Ask first. Default offer: keep their content and add a section for what we built. Other options: write a separate draft for them to compare, or replace it (only if they explicitly say so). Touch nothing until they answer.
- **LEARN.md already exists:** append a new section for this feature. Don't rewrite the old content.

## README.md (always)

A GitHub-ready README, short and scannable:

1. `# Project name` and a one-line pitch.
2. **Features:** a short bullet list of what it actually does.
3. **Screenshot:** a placeholder line (`![screenshot](screenshot.png)`) with a note to add one, for visual projects only.
4. **Installation:** exact steps (or "no installation needed, open `index.html`").
5. **Usage:** exact commands or clicks, with an example.
6. **Project structure:** each file with one line on what it does.
7. **Tech stack:** languages and libraries.
8. **License:** if the user hasn't picked one, suggest MIT in one line and ask.
9. **Credit line** at the bottom:
   - **Teach mode:** credit the user first. E.g. "Built by **<user, or 'me'>** together with Claude: I made the decisions and wrote parts of the code myself, step by step." Ask for their name or GitHub handle if you don't know it. Otherwise write it in the first person, as if the user wrote it.
   - **Direct mode:** "Built together with Claude."

## LEARN.md (only if the user said yes)

For someone who doesn't know how to code but wants to learn. Plain everyday words. Every technical term is explained the first time it appears.

1. **What this project does:** 2–4 sentences, no jargon, with an everyday analogy.
2. **How the pieces fit together:** which file does what and how they talk to each other. A tiny text diagram helps.
3. **Piece by piece:** for each file, go section by section. Show a short code snippet, then explain what it does and *why* it's written that way. Follow the order the code runs in.
4. **Glossary:** every term used (variable, function, event, …), each in one plain sentence.
5. **Try next:** 3–5 small exercises that change the code, from easiest to hardest. E.g. "Change the greeting text", "Show an error if the box is empty".

## After writing

Tell the user which files you wrote. Then, **if the README isn't in English**, ask whether they'd like an English copy. If yes, write it as `README.en.md` and add a language link at the top of both files: `[English](README.en.md) | [<name of the user's language, in that language>](README.md)`, e.g. `Deutsch` or `Español`.
