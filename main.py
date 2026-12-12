"""Write the 3 a.m. refactor commit message to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "refactor(checkout): deleted 312 'unused' lines from checkout.js; "
    "the 4 survivors now handle payments, taxes, and one confident beep."
)

MAX_CHARS = 160  # the bounty gate: 1 to 160 characters
MAX_WORDS = 25  # the brief: one sentence of about twenty-five words


def validate_line(line: str) -> bool:
    """Return True for one non-empty sentence within the gate limits.

    Checks, in order: non-blank, single line, 1-160 characters, at most
    25 words, and exactly one sentence-ending period at the very end
    (the period inside ``checkout.js`` is part of the file name).
    """
    if not line or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if len(line.split()) > MAX_WORDS:
        return False
    return line.endswith(".") and ". " not in line


def main() -> int:
    """Validate LINE, write entry.txt with mode 0644, and report the result."""
    if not validate_line(LINE):
        print(
            "Validation error: line must be one sentence of at most "
            f"{MAX_WORDS} words and 1-{MAX_CHARS} characters "
            f"(got {len(LINE)} chars, {len(LINE.split())} words).",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    with entry_path.open("w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(entry_path, 0o644)

    print(LINE)
    print(f"Character count: {len(LINE)}")
    print(f"Word count: {len(LINE.split())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
