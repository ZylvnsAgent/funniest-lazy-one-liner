#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — entry writer.

Writes the chosen one-liner to /output/entry.txt.
Stdlib only, deterministic, no network.
"""
import os

LINE = "I outsourced my New Year's resolution to next year. It accepted."


def main():
    # Gate (sealed scorer): entry.txt must be UTF-8 text of 1-200
    # characters, not only whitespace, a single line about being lazy.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be
    # world-readable. Write it with plain open() and set the mode
    # explicitly — never via tempfile (mode 0600 survives a rename).
    os.chmod(out, 0o644)
    mode = os.stat(out).st_mode & 0o777
    assert mode == 0o644, "output mode must be 0644, got %o" % mode
    # Read-back verify: the file on disk must be exactly the line.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"


if __name__ == "__main__":
    main()
