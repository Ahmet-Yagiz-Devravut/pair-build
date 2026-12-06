# Contributing to pair-build

Thanks for helping. pair-build is a set of Markdown instructions for Claude, so most contributions are about **wording and behavior**, not code.

## Ways to help

- **Report a behavior problem:** Claude did something the skill should have prevented (dumped all the code, answered in the wrong language, skipped the opening questions…). Use the *Behavior report* issue template and paste the relevant part of the conversation.
- **Add a behavior scenario:** see [Testing](#testing) below.
- **Improve wording:** clearer instructions in `skills/pair-build/*.md` usually mean more reliable behavior.
- **Translate the README:** add `README.<lang>.md` and link it at the top of `README.md`.

## Ground rules for skill files

- Skill files are written in **English**. Anything the user sees must be produced **in the user's language**. Don't hard-code one language in examples without marking it as "translate".
- Keep `SKILL.md` short (under ~170 lines). Details belong in the reference files.
- The skill folder must work when copied alone into `~/.claude/skills/`, so don't reference paths outside `skills/pair-build/`.
- Never add an instruction that lets Claude write the whole project in one go.

## Testing

There are two kinds of tests.

1. **Structural checks.** These are fast and run anywhere:

   ```
   python tests/check.py
   ```

2. **Behavior scenarios.** Each set in `tests/scenarios/` comes as a pair: `<name>.md` holds the situations and user messages, and `<name>.assertions.md` says what a correct reply looks like. To run one, give a fresh Claude session the skill files and the scenario file only (**not** the assertions file), ask for its replies, then check them against the assertions.

   When you change a skill file, first run the affected scenarios **before** your change and see one fail, then run them again after the change and see them pass. A scenario that passes without the change doesn't prove anything.

## Pull requests

- One topic per PR. Describe the behavior you changed and which scenarios you ran.
- Run `python tests/check.py` and make sure it reports `0 failure(s)`.
- If you change the README visuals, edit `scripts/make_assets.py` and regenerate with `python scripts/make_assets.py`. Don't edit the SVGs by hand.

## License

By contributing you agree that your contributions are licensed under the [MIT License](LICENSE).
