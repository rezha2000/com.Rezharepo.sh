#!/usr/bin/env python3
"""Smoke tests for the Cosmetic Shopping Assistant AIML bot."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from run_chat import build_bot  # noqa: E402


def assert_contains(response: str, needle: str, question: str) -> None:
    if needle.lower() not in response.lower():
        raise AssertionError(
            f"Expected {needle!r} in response to {question!r}, got: {response!r}"
        )


def main() -> int:
    bot = build_bot()

    cases = [
        ("HI", "Welcome to our cosmetic online store"),
        ("MY SKIN IS DRY", "hyaluronic acid"),
        ("WHAT PRODUCTS DO YOU HAVE", "Skincare"),
        ("MY ORDER NUMBER IS 12345", "order 12345"),
        ("HOW TO RETURN", "30 days"),
        ("BYE", "Have a beautiful day"),
    ]

    for question, expected in cases:
        response = bot.respond(question)
        assert_contains(response, expected, question)
        print(f"PASS: {question}")

    print(f"\nAll {len(cases)} smoke tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
