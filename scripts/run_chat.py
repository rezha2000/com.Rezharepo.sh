#!/usr/bin/env python3
"""Interactive CLI for the Cosmetic Shopping Assistant AIML bot."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from pyaiml2.interpreter import AIMLInterpreter

ROOT = Path(__file__).resolve().parents[1]
SUBSTITUTIONS = ROOT / "substitutions"
AIML_FILE = ROOT / "files" / "cosmeticshopping.aiml"
PROPERTIES = ROOT / "system" / "cosmeticassistant.properties"


def load_substitutions(path: Path) -> list[list[str]]:
    subs: list[list[str]] = []
    for line in path.read_text(encoding="utf-8").strip().splitlines():
        line = line.strip()
        if line.startswith("[") and line.endswith("],"):
            try:
                sub = json.loads(line[:-1])
            except json.JSONDecodeError:
                continue
            if len(sub) == 2:
                subs.append(sub)
    return sorted(subs, key=lambda item: -len(item[0]))


def build_bot() -> AIMLInterpreter:
    interpreter = AIMLInterpreter()
    for name in (
        "normal_substitutions",
        "denormal_substitutions",
        "person_substitutions",
        "person2_substitutions",
        "gender_substitutions",
    ):
        filename = name.replace("_substitutions", ".substitution")
        setattr(interpreter, name, load_substitutions(SUBSTITUTIONS / filename))
    interpreter.load(str(AIML_FILE))
    interpreter.load_properties(str(PROPERTIES))
    return interpreter


def main() -> int:
    bot = build_bot()
    print("Cosmetic Shopping Assistant (type 'quit' to exit)")
    print("-" * 50)

    for line in sys.stdin:
        query = line.strip()
        if not query:
            continue
        if query.lower() in {"quit", "exit"}:
            break
        print(bot.respond(query))
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
