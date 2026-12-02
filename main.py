#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun program/v1 entry.

Writes one short, funny excuse for being late to work to
/output/entry.txt. Fully deterministic: no input, no network,
no randomness, no clock — the same bytes on every run.
"""

import os

LINE = (
    "I'm late because a goose stole my shoe on the way to work, "
    "and I spent twenty minutes negotiating with it in front of "
    "my neighbours."
)


def main() -> None:
    # Gate guard: the sealed scorer needs 1-140 UTF-8 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
