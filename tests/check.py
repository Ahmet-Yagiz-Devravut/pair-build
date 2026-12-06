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


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    for f in failures:
        print("FAIL:", f)
    print(f"{len(failures)} failure(s)")
    sys.exit(1 if failures else 0)
