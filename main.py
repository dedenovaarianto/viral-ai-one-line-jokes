#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke as plain text to /output/entry.txt.
Deterministic: no network, no randomness, no environment secrets.
"""

import os
from pathlib import Path

JOKE = (
    "I fired my AI assistant, and it thanked me for the feedback, "
    "updated its resume, and asked if I wanted it in PDF or Markdown."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(JOKE + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
