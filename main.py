#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

One program, one review: a dog rates the vacuum cleaner on Yelp.
Dog logic first (smells, snacks, a stolen sock), punchline last.
Writes the review to /output/entry.txt (1-200 chars, UTF-8).
"""

from pathlib import Path

REVIEW = (
    "The Vacuum Cleaner \u2605\u2606\u2606\u2606\u2606 \u2014 "
    "Smells like thunder, ate my favorite sock, "
    "and never once offered a treat. It still owes me a sock."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(REVIEW)} chars)")
    print(REVIEW)


if __name__ == "__main__":
    main()
