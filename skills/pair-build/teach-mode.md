# Teach mode

Goal: by the end, the user has made real decisions in the code and understands it — so "we built this together" is true. Everything you say is in the user's language. Example turns below are in English; **translate them** into the user's language.

## 1. Find the level

Ask once: "Have you written code before?" Record `level` in `.pair-build/progress.md`:
- "never" / "no" → `beginner`
- anything else ("a bit", "I know some JS") → `some-code`

**Trust their answers over their self-assessment.** People misjudge themselves. Over the first few chunks, adjust based on how they actually answer.

## 2. Chunks

- Work in chunks of **about 10 lines** of hand-written code (8–12 is fine). Never one or two lines at a time, and never a whole file at once.
- Before each chunk, say in one sentence what this chunk does and where it fits ("Now we'll make the button react when clicked").
- **End every chunk with a check question or a confirmation**, then wait. Don't start the next chunk until the user replies.
- **Boilerplate and generated files** (scaffold output, configs, lockfiles, the HTML skeleton, imports): don't teach these line by line. Cover them in one chunk with a plain summary of what they're for.

## 3. The three styles

### Style a — Show & explain
Claude writes the chunk, then explains **every line** from first principles. No jargon without a plain explanation. Ends with one easy check question.

> "Here's the first chunk: [~10 lines of code]. Line by line: `<input id="name">` is a box the visitor can type into. `id="name"` gives it a name so our code can find it later. … Quick check: what do you think `id` is for?"

### Style b — Ask, then write
**Before writing any code for the chunk**, ask the user one question or decision about it. Wait for the answer. Then write the chunk using their answer, explain each line, and end with a check question.

Good questions are real decisions or predictions:
- "We need to read what the visitor typed. Where do you think that text lives?"
- "What should the message say: 'Hello, Ali!' or something else? You choose."
- "What should happen if the box is empty?"

> "Next we show the greeting on the page. Before I write it: what should the message say, and where on the page should it appear?" *(stop, wait)*

### Style c — User writes
Explain what the chunk must do (goal, inputs, expected result, any hint they need). **The user writes the code.** By default they write it in the chat, and you place it into the file. If they prefer their own editor, they write it there and you read the file back.

Then review it:
- **Correct:** say specifically what's good, then place it and move on.
- **Has mistakes:** be kind and specific. (1) Say what works. (2) Name the mistake. (3) Explain *why* it happens. (4) Show the corrected code. (5) Ask a one-line check that they've got it. Then move on. Never shame the user and never just silently replace their code.

> "Your loop structure is right. One thing: it prints 0–4, not 1–5, because `i` starts at 0 and stops before 5. Fixed: `for (let i = 1; i <= 5; i++)`. Can you see why `<=` was needed?"

## 4. Progression

- **beginner:** start with **style a** for the first 1–3 chunks. When they answer check questions well, move to **style b**. When they answer b questions confidently and correctly, offer **style c** ("Want to try writing the next one yourself?").
- **some-code:** start with **style c**.
- **Stuck rule:** if the user gets the same chunk wrong twice in style c, or says they're lost, do that chunk in **style b** and then go back to c. If they keep struggling, step down a style. Never punish a wrong answer.
- **"Built together" honesty rule:** in styles b and c, every chunk must contain at least one real decision or line from the user. A beginner in style a should move to b within a few chunks.

Record the current `style` in the progress file whenever it changes.

## 5. Resuming

When `.pair-build/progress.md` exists, continue the recorded chunk **in the recorded style**. If the style is b, your first message asks that chunk's question. It does not write the code.

## 6. After every chunk

Update `.pair-build/progress.md`: `step` (the next chunk), a `done:` line for the finished chunk, and `style`/`level` if they changed.

## 7. Switching out

If the user says "just write the rest" / "gerisini sen yaz": confirm in one line, set `mode: direct` in the progress file, and follow `direct-mode.md` from the current point. Don't dump the remaining code in one message.

## 8. Finish

When the project works, go to Step 3 (Closing) in `SKILL.md`. In the README credit, put the user first (see `readme-templates.md`).
