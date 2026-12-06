<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" alt="pair-build: build it with Claude, not just by Claude" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-0F7B6C?style=flat-square"></a>
  <a href="https://docs.claude.com/en/docs/claude-code/plugins"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-6E56CF?style=flat-square"></a>
  <img alt="Version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-59636E?style=flat-square">
  <a href="CONTRIBUTING.md"><img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-0F7B6C?style=flat-square"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.tr.md">Türkçe</a>
</p>

---

**pair-build** is a [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin that changes *how* Claude builds a project with you. Instead of dropping a finished app into your folder, Claude builds it **together with you**. If you want to learn, it teaches you line by line. If you just want it done, it builds step by step with your approval at each step. At the end it writes a GitHub-ready `README.md` and, if you want it, a plain-language `LEARN.md`, in **your** language.

The goal: when the project is done, you can honestly say *"I built this with Claude"*, and you understand what you built.

## Contents

- [Features](#features)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Example](#example)
- [FAQ](#faq)
- [Roadmap](#roadmap)
- [Contributing](#contributing)

## Features

| Feature | What it does |
|---|---|
| **Asks before it codes** | Two questions before the first line: *Do you want a LEARN.md? Should I explain each line as we go?* |
| **Adaptive teaching** | Code is written in ~10-line chunks. Claude explains, asks you to decide, or lets you write, depending on your level. |
| **Step-by-step building** | In Direct mode Claude still never dumps the whole project. It plans, builds one step, shows the result and waits for your OK. |
| **Two READMEs** | `README.md` for GitHub, and `LEARN.md` that explains the project to someone who can't code yet, with a glossary and exercises. |
| **Your language** | The skill is written in English, but Claude talks to you and writes every file in the language you use. |
| **Resumable** | Progress is saved in `.pair-build/progress.md`, so you can stop today and continue tomorrow. |
| **Works with Superpowers** | If [Superpowers](https://github.com/obra/superpowers) is installed, Direct mode hands planning to it. |

## Quick start

**1. Install** (inside Claude Code):

```
/plugin marketplace add Ahmet-Yagiz-Devravut/pair-build
/plugin install pair-build@pair-build
```

<details>
<summary>Manual install (skill only)</summary>

Copy the `skills/pair-build` folder into `~/.claude/skills/`. The skill works on its own; you only lose the `/pair-build` command.

</details>

**2. Ask for something new:**

```
build me a tip calculator
```

Or start it explicitly:

```
/pair-build a snake game that runs in the browser
```

pair-build only starts when you build something new. For bug fixes, small edits, reviews and questions, Claude works as usual.

## How it works

```mermaid
flowchart TD
    A["You: build me X"] --> B{"Two questions"}
    B -->|"Explain each line"| T["Teach mode"]
    B -->|"Just write it"| D["Direct mode"]
    T --> TA["a · Claude writes<br/>and explains"]
    TA --> TB["b · You decide,<br/>Claude writes"]
    TB --> TC["c · You write,<br/>Claude reviews"]
    D --> DS["Plan → one step →<br/>result → your OK"]
    TC --> R["README.md<br/>+ LEARN.md"]
    DS --> R
```

### Teach mode

Code is written in chunks of about 10 lines. How you take part depends on your level and changes as you learn:

| Style | What happens | Starts here |
|---|---|---|
| **a · Show and explain** | Claude writes the chunk and explains every line from first principles, then asks a quick check question. | You have never coded |
| **b · Ask, then write** | Before writing, Claude asks *you* a question or a decision ("what should the button say?"), then writes it your way and explains it. | After a few good answers |
| **c · You write** | Claude explains the goal, you write the code, Claude reviews it and corrects mistakes kindly, explaining why. | You already know some code |

If you get the same chunk wrong twice in style c, Claude switches to style b for that chunk and then goes back. Nobody gets scolded. Every chunk in b and c contains at least one real decision or line from you, so "built together" stays true.

### Direct mode

Claude writes the code, but never all at once. It shows a short plan, then does one step at a time with a one-line *what and why*, shows the result and waits for your approval. You can switch between modes any time ("just write the rest", "wait, explain this").

### At the end

| File | For | Contents |
|---|---|---|
| `README.md` | GitHub visitors | Features, installation, usage, project structure, tech stack, license, credit line |
| `LEARN.md` *(optional)* | People learning to code | What it does in everyday words, how the pieces fit, file-by-file explanations, glossary, exercises |
| `README.en.md` *(optional)* | Global readers | An English copy, offered when your README is in another language |

## Example

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo-dark.svg">
    <img src="assets/demo-light.svg" alt="Example Teach mode conversation: two opening questions, a first chunk explained line by line, then a decision handed to the user" width="760">
  </picture>
  <br>
  <sub>An example conversation showing the flow of Teach mode. Claude replies in the language you write in.</sub>
</p>

## FAQ

<details>
<summary><b>Does it slow me down?</b></summary>

Teach mode is slower on purpose, because you are learning. Direct mode only adds a short approval between steps. You can switch to Direct mode at any moment.

</details>

<details>
<summary><b>Will it ask me two questions every time I ask for something?</b></summary>

No. It only starts when you build something new: a project, an app, a tool, or a substantial feature. Bug fixes, small edits, code reviews and questions work as usual.

</details>

<details>
<summary><b>Which languages does it support?</b></summary>

Any language Claude speaks. The language of your first request is saved, so a short "ok" or an English error message you paste won't switch it.

</details>

<details>
<summary><b>What if my project already has a README?</b></summary>

pair-build never overwrites it silently. It asks first and, by default, adds a section for what you built.

</details>

<details>
<summary><b>Do I need Superpowers?</b></summary>

No. pair-build works on its own. If Superpowers is installed, Direct mode uses it for planning; Teach mode is always run by pair-build.

</details>

<details>
<summary><b>Can I continue tomorrow?</b></summary>

Yes. Open the same folder and say "let's continue". Claude reads `.pair-build/progress.md` and picks up at the same chunk, mode and style. Add `.pair-build/` to your `.gitignore`; Claude suggests this too.

</details>

## Roadmap

- [ ] A recorded demo GIF from a real session
- [ ] More behavior scenarios in `tests/scenarios/` (more languages, more project types)
- [ ] Optional quiz at the end of Teach mode
- [ ] Translations of this README

Ideas are welcome. [Open an issue](https://github.com/Ahmet-Yagiz-Devravut/pair-build/issues/new/choose).

## Project structure

```
.claude-plugin/          plugin and marketplace manifests, icon
skills/pair-build/
  SKILL.md               main flow: questions → mode → closing
  teach-mode.md          adaptive a / b / c teaching
  direct-mode.md         step-by-step building, Superpowers handoff
  readme-templates.md    README.md and LEARN.md templates
commands/pair-build.md   the /pair-build command
tests/                   structural checks and behavior scenarios
assets/                  README images (generated by scripts/make_assets.py)
```

## Contributing

Contributions are welcome: bug reports, new behavior scenarios, translations and wording improvements. See [CONTRIBUTING.md](CONTRIBUTING.md). Before opening a pull request, run:

```
python tests/check.py
```

## License

[MIT](LICENSE) © 2026 Ahmet-Yagiz-Devravut
