"""The Houseplant's Long Memory — one-line note entry.

The plant has adapted: it leans toward rain it cannot drink and no
longer expects water when it hears its owner's key in the door.
"""

import os
import sys

NOTE = (
    "No rush at all — my newest leaf leans toward the rain on the glass now; "
    "your key in the door stopped meaning water long ago."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(note: str) -> str:
    """Return the note unchanged if it fits the one-line gate."""
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if not MIN_CHARS <= len(note) <= MAX_CHARS:
        raise ValueError(f"note is {len(note)} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    if not note.strip():
        raise ValueError("note must not be only white space")
    return note


def main() -> int:
    note = validate(NOTE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(note)
    print(f"wrote {len(note)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
