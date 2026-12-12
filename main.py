"""Writes one 'works on my machine' excuse line (<=200 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Must be your cache: mine was warm at 4:59pm Friday, when Dana from ops watched me "
    "double-click deploy and the clock rolled over to UTC."
)

MAX_CHARS = 200


def render() -> str:
    excuse = ENTRY.strip()
    if not excuse:
        raise SystemExit("entry is empty")
    if "\n" in excuse:
        raise SystemExit("entry must be a single line")
    if len(excuse) > MAX_CHARS:
        raise SystemExit("entry is %d characters, over the %d gate" % (len(excuse), MAX_CHARS))
    return excuse


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
