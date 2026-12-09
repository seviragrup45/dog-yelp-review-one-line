#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun bounty entry.

Writes one funny Yelp review, written by a dog, to /output/entry.txt.
Deterministic: the same review every run.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 The vacuum: excellent crumb-eater, "
    "terrible sharer, and it swallowed my favorite sock. "
    "I bark at it daily out of pure respect."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 characters of non-blank UTF-8 text.
    if not 1 <= len(REVIEW) <= 200 or not REVIEW.strip():
        raise ValueError("review fails the make.fun gate (1-200 chars)")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
