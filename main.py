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


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
