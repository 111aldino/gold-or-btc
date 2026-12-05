"""Gold or Bitcoin: One Line, One Year Out — entry writer.

Writes a single line to /output/entry.txt. Stdlib only, no network,
deterministic: the same bytes on every run.
"""

import sys
from pathlib import Path

ENTRY = "Bitcoin: $43k, down 65%, $4B liquidated, fear at 9 — leverage flushed, issuance 0.8%/yr; it may halve again, but forced sellers are spent."

DEFAULT_OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate checks: UTF-8, one line, 1-140 characters, not whitespace-only.
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
