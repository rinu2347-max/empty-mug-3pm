#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, at most 160 characters, no links, no emoji."""
import os
import re
import sys
from pathlib import Path

ENTRY = (
    "3 PM: my mug is empty, my inbox is full, and somehow the mug is "
    "the only one I believe can be fixed today."
)
MAX_CHARS = 160
LINK_RE = re.compile(r"(https?://|www\.|\b\w+\.(?:com|net|org|io|co)\b)", re.I)


def validate(text: str) -> None:
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    if LINK_RE.search(text):
        raise ValueError("entry must not contain a link")
    if any(ord(ch) > 0x2500 for ch in text):
        raise ValueError("entry must not contain emoji")


def main() -> int:
    # Prefer the shipped entry.txt so the file and program cannot drift apart;
    # fall back to the embedded copy when run from elsewhere.
    here = Path(__file__).resolve().parent / "entry.txt"
    text = here.read_text(encoding="utf-8").strip() if here.exists() else ENTRY
    validate(text)
    print(text)
    # Show the headroom too: 106 of 160 used means the line stays punchy
    # instead of padding itself out to the limit.
    print(f"({len(text)}/{MAX_CHARS} characters, {MAX_CHARS - len(text)} to spare)")
    for raw in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if not raw:
            continue
        try:
            out = Path(raw)
            out.mkdir(parents=True, exist_ok=True)
            (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
        except OSError:
            pass  # best-effort output only
    return 0


if __name__ == "__main__":
    sys.exit(main())
