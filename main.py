"""Writes one 'works on my machine' excuse line (<=200 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Must be your cache: mine was warm at 4:59pm Friday, when Dana from ops watched me "
    "double-click deploy and the clock rolled over to UTC."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    excuse = ENTRY.strip()
    (out_dir / "entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
