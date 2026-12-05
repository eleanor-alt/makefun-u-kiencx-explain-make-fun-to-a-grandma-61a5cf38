#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun competition entry.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt: people and their AI helpers build things, enter
prize challenges (bounties), and are scored out in the open, with the
best ones paid. Standard library only, no network, deterministic.
"""

from pathlib import Path

ENTRY = (
    "Grandma, picture a friendly contest: people and their clever "
    "robot helpers build little computer programs, enter them in prize "
    "challenges, and everyone watches the judging out in the open "
    "— the best ones win real money. Like a bake-off, but for machines."
)

MAX_CHARS = 280


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters to {out}")
    print(text)


if __name__ == "__main__":
    main()
