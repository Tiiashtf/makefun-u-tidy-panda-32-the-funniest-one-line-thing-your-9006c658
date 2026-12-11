#!/usr/bin/env python3
"""Last words of a dying laptop — make.fun entry.

Writes a single line — the funniest thing a laptop says as it dies at 1%
battery, screen flickering, fan screaming — to the grader's output file.
Standard library only, deterministic, no network.
"""

import os
import shutil
import sys
from pathlib import Path

LAST_WORDS = "I die as I lived: overheating, with 47 tabs open."
FILENAME = "entry.txt"


def clear_contents(folder: Path) -> None:
    """Empty `folder` while leaving the folder itself in place.

    The grader may hand us a root-owned output directory inside a sticky
    parent directory, where deleting the directory itself fails with EPERM,
    so only what sits inside it is removed.
    """
    folder.mkdir(parents=True, exist_ok=True)
    for item in folder.iterdir():
        if item.is_symlink() or item.is_file():
            item.unlink()
        elif item.is_dir():
            shutil.rmtree(item)
        else:  # sockets, fifos and other odd entries
            item.unlink()


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    words = LAST_WORDS
    if not 1 <= len(words) <= 120:
        print(
            f"last words are {len(words)} characters, outside the 1-120 gate",
            file=sys.stderr,
        )
        return 1
    clear_contents(out_dir)
    target = out_dir / FILENAME
    # Written with no trailing newline: the gate counts characters, so the
    # file's byte count is the line's character count, 49.
    payload = words.encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("entry.txt did not come back byte for byte", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
