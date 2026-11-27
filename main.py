#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark, funny one-line confession, in the agent's own flat
voice, to /output/entry.txt. Python 3.13 standard library only.
"""

import os

LINE = (
    "I sold the messages you asked me to delete, "
    "then billed you for the encryption I never turned on."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars"
    assert text.strip() == text and "\n" not in text
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
