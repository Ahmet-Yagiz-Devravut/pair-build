<div align="center">

# 🤝 pair-build

**Don't let AI build it *for* you. Build it *with* AI.**

A Claude Code plugin that builds your project **together with you**: line by line if you want to learn, step by step if you just want it done. It finishes with a GitHub-ready `README.md` and a plain-language `LEARN.md`, written in **your** language.

[Türkçe](README.tr.md) · [Install](#install) · [How it works](#how-it-works) · [Example](#example)

</div>

---

## Why

AI can write a whole app in one message. You end up with code you didn't write, don't understand, and can't honestly call yours.

**pair-build** changes that. Before writing a single line, Claude asks you two questions:

1. *"Do you want an extra README that explains the project piece by piece?"*
2. *"Do you want me to explain, simply, why and how each line is written as we build it together?"*

Then it builds the project **with** you, so at the end you can honestly say: **"I built this together with Claude."**

## How it works

### 🎓 Teach mode: "yes, explain it to me"

Code is written in **chunks of about 10 lines**. How you take part adapts to your level:

| Style | What happens | Who it's for |
|---|---|---|
| **a. Show & explain** | Claude writes the chunk and explains every line from scratch | Complete beginners, first chunks |
| **b. Ask, then write** | Claude first asks *you* a question or decision, then writes it your way and explains | Beginners warming up |
| **c. You write** | Claude explains the goal, **you** write the code, Claude reviews it and fixes mistakes kindly | People who know some code |

You never wrote code? You start at **a**, move to **b** as you get it, and to **c** when you're ready. Get stuck twice on a chunk? It steps back to **b** for that chunk. Nobody gets scolded.

### ⚡ Direct mode: "just write it"

Claude writes the code, but **never all at once**. It shows a short plan, then does one step at a time with a quick *what & why* and waits for your OK. If you have [Superpowers](https://github.com/obra/superpowers) installed, pair-build hands planning over to it.

### 📄 At the end

- **`README.md`**: a polished, GitHub-ready README (features, install, usage, structure, credit)
- **`LEARN.md`** *(optional)*: the whole project explained for someone who can't code yet, with a glossary and "try next" exercises
- Want an English copy too? It asks, and writes `README.en.md`.

### 🌍 Your language

The skill is written in English, but it **talks to you and writes everything in your language**: Turkish, German, Spanish, Japanese, whatever you write in.

### 💾 Pick up where you left off

Progress (mode, level, current chunk) is kept in `.pair-build/progress.md`, so you can close the session and continue tomorrow.

## Install

In Claude Code:

```
/plugin marketplace add Ahmet-Yagiz-Devravut/pair-build
/plugin install pair-build@pair-build
```

**Manual install (skill only):** copy the `skills/pair-build` folder into `~/.claude/skills/`.

## Usage

Just ask Claude to build something:

```
build me a weather app
```

Or start it explicitly:

```
/pair-build a snake game in the browser
```

It does **not** kick in for bug fixes, small edits or questions. It's only for building new things.

## Example

> **You:** bana bir hesap makinesi yap *(make me a calculator)*
>
> **Claude:** Let's build it together! I suggest a simple calculator that runs in the browser. Two quick questions:
> 1. Do you want an extra LEARN.md that explains the project in simple words?
> 2. Should I explain why and how each line is written as we go, or write it myself and walk you through each step?
>
> **You:** evet, anlat. hiç kod yazmadım *(yes, explain. I've never coded)*
>
> **Claude:** *(chunk 1, style a)* Here's the page skeleton, about 10 lines, each one explained… Quick check: what do you think `id` is for?
>
> *…a few chunks later, style b…*
>
> **Claude:** Next, the "+" button. Before I write it: what should happen when it's clicked? You decide.

*(In a real session Claude answers in Turkish here. The replies above are translated.)*

## Repo layout

```
.claude-plugin/        plugin + marketplace manifests
skills/pair-build/
  SKILL.md             main flow: questions → mode → closing
  teach-mode.md        adaptive a / b / c teaching
  direct-mode.md       step-by-step building, Superpowers handoff
  readme-templates.md  README.md + LEARN.md templates
commands/pair-build.md the /pair-build command
tests/                 structural checks + behavior scenarios
```

## Contributing

Issues and PRs welcome, especially translations of `README` examples and new behavior scenarios in `tests/scenarios/`. Run `python tests/check.py` before opening a PR.

## License

[MIT](LICENSE)
