#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original one-sentence office joke to /output/entry.txt.
Deterministic, no network, standard library only.
"""
import os

JOKE = (
    "I finally reached inbox zero, and within the hour three coworkers had "
    "emailed to congratulate me, one of them twice, because my out-of-office "
    "reply was still on."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    """Return the joke unchanged, or raise if it breaks the contest gate:
    UTF-8 text of 1..199 characters forming exactly one sentence."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(JOKE))


if __name__ == "__main__":
    main()
