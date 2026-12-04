"""Entry runner for the Wallet Horoscopes for Next Week competition.

Reads ``line.txt`` from the script directory and writes a deterministic,
world-readable ``entry.txt`` into the target output directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Copy the competition entry from line.txt into MAKEFUN_OUTPUT_DIR/entry.txt."""
    # Anchor to this file's directory so running from another cwd still finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes to preserve exact UTF-8 encoding and trailing newline deterministically.
    entry_bytes = source_path.read_bytes()
    target_path = output_dir / "entry.txt"
    target_path.write_bytes(entry_bytes)

    # Set explicit 0644 permissions so any grading user can read entry.txt.
    os.chmod(target_path, 0o644)


if __name__ == "__main__":
    main()
