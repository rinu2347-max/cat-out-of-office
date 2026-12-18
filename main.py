"""Cat's Out-of-Office — write the one-line auto-reply entry.

Writes the exact entry to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when the
``MAKEFUN_OUTPUT_DIR`` environment variable is set, otherwise to
``/output/entry.txt``.

Validation (fails hard with ``ValueError`` / non-zero exit on violation):
  * exactly one line (no embedded newline or carriage return),
  * 1-200 characters long,
  * encodable as UTF-8.

Troubleshooting:
  * PermissionError on /output -> set MAKEFUN_OUTPUT_DIR to a writable
    directory, e.g. ``MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py``.
  * ValueError about length/lines -> the ENTRY constant was edited;
    restore it to a single line of 1-200 characters (see entry.txt).
  * UnicodeEncodeError -> ENTRY contains characters that are not valid
    UTF-8 text; replace them with plain ASCII/UTF-8 characters.
  * entry.txt differs from output -> keep entry.txt and ENTRY in sync; edit both together.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Out of office: asleep on your warm laptop; my $80 bed lost to a "
    "cardboard box. Bowl showing bottom = emergency, open a can. "
    "Shake the treats and I may open one eye. Not both."
)

MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return ``entry`` if valid, otherwise raise ``ValueError``."""
    if not isinstance(entry, str):
        raise ValueError(f"entry must be str, got {type(entry).__name__}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line (no newline/CR)")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    # Fail hard if the text cannot be represented as UTF-8
    # (e.g. lone surrogates slipped in via an edit).
    try:
        entry.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc
    return entry


def output_path() -> Path:
    """Resolve the output file, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    entry = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write the single line plus a trailing newline (standard text file);
    # the entry itself contains no newline.
    path.write_text(entry + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {len(entry)}-character entry to {path}")
    print(entry)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
