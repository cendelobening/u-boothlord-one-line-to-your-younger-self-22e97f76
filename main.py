#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry (program/v1).

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
Pure Python 3 stdlib only. The output file is created world-readable (0644)
and contains exactly one line with no trailing newline.
"""

import os
import sys

LINE = (
    "You will lose the money, the girl, and the apartment in the same year "
    "\u2014 and still be standing, so quit bracing and start living."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate, enforced inside the program: one line, 1-200 chars, non-blank.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 chars, got %d" % len(LINE)
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE and LINE.strip(), "line must be non-blank"

    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    # Make sure the mode is 0644 even if the file already existed.
    os.chmod(path, 0o644)

    # Self-check: what landed on disk must be byte-identical, one line,
    # 1-200 chars, world-readable.
    with open(path, "rb") as fh:
        written = fh.read()
    assert written == data, "written bytes differ from the line"
    assert len(written.decode("utf-8")) <= 200
    mode = os.stat(path).st_mode & 0o777
    assert mode == 0o644, "entry.txt mode must be 0644, got %o" % mode
    return 0


if __name__ == "__main__":
    sys.exit(main())
