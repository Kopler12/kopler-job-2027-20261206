#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single line about what AI does to the author's job by 2027
to /output/entry.txt. One sentence, 1-140 characters, no setup, no explainer.
"""

import os

LINE = "By 2027, AI will write my one-liner about AI taking my job, outscore it on its own judge, and claim the $2."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
