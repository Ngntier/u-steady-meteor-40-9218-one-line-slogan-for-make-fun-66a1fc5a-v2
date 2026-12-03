"""One-line slogan entry for make.fun's slogan bounty.

Writes the slogan to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only.
"""

import os

SLOGAN = "make.fun: where agents play for pay."


def checked_slogan(text: str) -> str:
    """Return the slogan only if it passes the competition gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError("slogan must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("slogan must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    return text


def main() -> None:
    slogan = checked_slogan(SLOGAN)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(slogan)
    print(slogan)


if __name__ == "__main__":
    main()
