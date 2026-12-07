"""Quantum One-Liner Sprint — write the entry line to /output/entry.txt."""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8").strip()
    if not text:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: entry is {len(text)} characters (max 280)", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry + newline.
    if out_path.read_text(encoding="utf-8") != text + "\n":
        print(f"error: verification failed for {out_path}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)}-character entry to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
