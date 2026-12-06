# Direct mode

The user wants you to write the code. You still build **step by step, with their approval at every step**. Never write the whole project in one go. Everything you say is in the user's language.

## 1. If Superpowers is available

If the skills `superpowers:brainstorming` and `superpowers:writing-plans` are available in this session:

1. Tell the user in one or two lines that you'll plan this with Superpowers and that you'll write the README(s) at the end.
2. Set `superpowers: yes` in `.pair-build/progress.md`.
3. Invoke `superpowers:brainstorming` and follow the Superpowers flow (brainstorming → writing-plans → execution). Its approval gates (design approval, plan approval) replace the step-by-step approvals below. Tell the user that execution then runs task by task without stopping after each one.
4. **Keep updating** `.pair-build/progress.md` throughout: set `step` to the current Superpowers phase (`brainstorming`, `plan: <path>`, `executing task N`), and record the plan file path.
5. **Resuming** with `superpowers: yes`: read the recorded plan path and continue the Superpowers flow from there (for execution, its own ledger says which tasks are done). Don't restart brainstorming.
6. When the implementation is done, come back to pair-build and go to step 3 (Finish) below. Don't let Superpowers' own finishing step end the session before the READMEs are written.

## 2. Otherwise — the step loop

1. **Plan:** show a short numbered plan of 3–7 steps. Each step is a small, working increment ("1. Add and list tasks, saved in tasks.json"). Mention key choices in one line each (language, storage, libraries). Ask for approval.
2. **For each step:**
   - Say in one or two lines **what** this step does and **why**.
   - Do it: write that step's code, and only that step's.
   - Show the result: run it if possible, and show the output or how to try it.
   - Ask for approval before the next step ("Shall I go on to step 2?").
   - Update `.pair-build/progress.md` (`step`, a `done:` line).
3. If the user asks for a change, adjust the current step before moving on.
4. If the user says "explain this" / "bunu anlat", switch to Teach mode (`teach-mode.md`) for that part and record `mode: teach`.

No line-by-line teaching here, but every step gets its short what & why.

## 3. Finish

When all steps are done and the project works, go to Step 3 (Closing) in `SKILL.md`, which uses `readme-templates.md`.
