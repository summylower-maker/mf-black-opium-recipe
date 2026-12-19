"""Deliver the perfume recipe entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_FILE = HERE / "entry.txt"
FALLBACK_DIR = Path("/output")
OUTPUT_NAME = "entry.txt"


def pick_output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else FALLBACK_DIR


def main():
    data = ENTRY_FILE.read_bytes()
    if not data.strip():
        print("entry.txt is empty, refusing to write an empty entry", file=sys.stderr)
        return 1
    target = pick_output_dir() / OUTPUT_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
