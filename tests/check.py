"""Structural checks for the pair-build plugin. Run: python -I tests/check.py"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER_REPO = "Ahmet-Yagiz-Devravut/pair-build"
failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)


def load_json(rel):
    p = ROOT / rel
    if not p.exists():
        failures.append(f"missing {rel}")
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        failures.append(f"{rel} is not valid JSON: {e}")
        return {}


def test_manifests():
    plugin = load_json(".claude-plugin/plugin.json")
    check(plugin.get("name") == "pair-build", "plugin.json name must be pair-build")
    check(plugin.get("license") == "MIT", "plugin.json license must be MIT")
    check(OWNER_REPO in plugin.get("repository", ""), "plugin.json repository must point to " + OWNER_REPO)
    market = load_json(".claude-plugin/marketplace.json")
    check(market.get("name") == "pair-build", "marketplace name must be pair-build")
    plugins = market.get("plugins", [])
    check(any(p.get("name") == "pair-build" and p.get("source") == "./" for p in plugins),
          "marketplace must list pair-build with source ./")
    check((ROOT / "LICENSE").exists() and "MIT" in (ROOT / "LICENSE").read_text(encoding="utf-8"),
          "LICENSE must exist and be MIT")
    gi = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").exists() else ""
    check(".pair-build/" in gi, ".gitignore must ignore .pair-build/")


SKILL_DIR = ROOT / "skills" / "pair-build"


def read(rel):
    p = ROOT / rel
    if not p.exists():
        failures.append(f"missing {rel}")
        return ""
    return p.read_text(encoding="utf-8")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def test_skill_md():
    text = read("skills/pair-build/SKILL.md")
    fm = frontmatter(text)
    check(re.search(r"^name:\s*pair-build\s*$", fm, re.M), "SKILL.md frontmatter name must be pair-build")
    check(re.search(r"^description:\s*.*Use when", fm, re.M), "SKILL.md description must start a 'Use when' trigger")
    check(len(text.splitlines()) <= 170, "SKILL.md should stay short (<=170 lines)")
    for ref in ("teach-mode.md", "direct-mode.md", "readme-templates.md", ".pair-build/progress.md"):
        check(ref in text, f"SKILL.md must reference {ref}")
    check("user's language" in text, "SKILL.md must state the user's-language rule")
    # Portability: the skill must not reach outside its own folder.
    check("../" not in text, "SKILL.md must not reference paths outside the skill folder")


def test_command():
    text = read("commands/pair-build.md")
    check(frontmatter(text) and "description:" in frontmatter(text), "command needs frontmatter description")
    check("pair-build" in text and "$ARGUMENTS" in text, "command must invoke pair-build with $ARGUMENTS")


def test_teach_mode():
    text = read("skills/pair-build/teach-mode.md")
    for needle in ("Style a", "Style b", "Style c", "10 lines", "stuck", "user's language",
                   "progress.md", "boilerplate"):
        check(needle.lower() in text.lower(), f"teach-mode.md must cover '{needle}'")


def test_direct_mode():
    text = read("skills/pair-build/direct-mode.md")
    for needle in ("superpowers:brainstorming", "superpowers:writing-plans", "approval",
                   "readme-templates.md", "progress.md"):
        check(needle.lower() in text.lower(), f"direct-mode.md must cover '{needle}'")


def test_readme_templates():
    text = read("skills/pair-build/readme-templates.md")
    for needle in ("README.md", "LEARN.md", "Glossary", "Built together with Claude",
                   "README.en.md", "already exists", "user's language"):
        check(needle.lower() in text.lower(), f"readme-templates.md must cover '{needle}'")


def test_no_outside_paths_in_skill():
    for p in SKILL_DIR.glob("*.md"):
        check("../" not in p.read_text(encoding="utf-8"), f"{p.name} must not reference paths outside the skill folder")


def test_repo_readmes():
    for rel in ("README.md", "README.tr.md"):
        text = read(rel)
        check(f"/plugin marketplace add {OWNER_REPO}" in text, f"{rel} must contain the marketplace install line")
        check("/plugin install pair-build@pair-build" in text, f"{rel} must contain the plugin install line")
        check("~/.claude/skills" in text, f"{rel} must explain manual copy install")
    check("README.tr.md" in read("README.md"), "README.md must link README.tr.md")
    check("README.md" in read("README.tr.md"), "README.tr.md must link README.md")


def test_final_review_fixes():
    skill = read("skills/pair-build/SKILL.md")
    fm = frontmatter(skill)
    # 1. Resume must be triggerable by "let's continue" in a folder with a progress file.
    check(".pair-build/progress.md" in fm, "description must trigger on continuing a project with .pair-build/progress.md")
    # 2. A finished project must not be resumed by a new request.
    check("step: finished" in skill, "Closing must write 'step: finished' to the progress file")
    check(re.search(r"finished.*Step 1", skill, re.S), "Step 0 must start fresh when the progress file says finished")
    # 3. Superpowers path keeps progress current and knows how to resume.
    direct = read("skills/pair-build/direct-mode.md")
    check("superpowers: yes" in direct and "resum" in direct.lower(), "direct-mode.md must say how to resume a Superpowers run")
    check("keep updating" in direct.lower(), "direct-mode.md must keep progress.md updated during Superpowers execution")
    # 5. Language is fixed in the progress file, not flipped by one message.
    check(re.search(r"^language:", skill, re.M), "progress file format must have a language: line")
    # 6. No hardcoded Turkish language link in the template.
    tmpl = read("skills/pair-build/readme-templates.md")
    check("[Türkçe](README.md)" not in tmpl, "readme-templates.md must not hardcode the Türkçe link")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    for f in failures:
        print("FAIL:", f)
    print(f"{len(failures)} failure(s)")
    sys.exit(1 if failures else 0)
