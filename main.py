"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
watching it for four billion years, to entry.txt under the output
directory (MAKEFUN_OUTPUT_DIR, default /output).

Deterministic, standard library only, no network access, no external
binaries. Validates the line strictly and verifies the written file
byte-for-byte before reporting success.
"""

import os

LINE = "Four billion years pulling your tides, and my thanks is a flag, one footprint, and a species that still howls at me like it's my fault."

MAX_CHARS = 200


def validate(line: str) -> None:
    """Fail loudly unless the entry is one non-empty line of 1-200 chars."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit(
            f"read-back mismatch: wrote {len(written)} bytes, "
            f"expected {len(LINE.encode('utf-8'))}"
        )
    print(f"wrote {len(LINE)}-char entry to {path}")


if __name__ == "__main__":
    main()
