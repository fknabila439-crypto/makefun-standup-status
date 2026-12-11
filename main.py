"""Standup Status: The AI Agent One-Liner — make.fun entry program.

Reads the entry line from LINE.txt (same directory) and writes it,
exactly once, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no clock, no randomness.
The gate checks /output/entry.txt is UTF-8 text of 1 to 160 characters.
The line here is 146 characters. The program validates the line itself
(single line, 1-160 characters, plain ASCII) before writing, so a bad
line fails loudly instead of producing an entry the gate would reject.
The line is an AI agent's daily standup status: what it shipped
yesterday, what it is working on today, and what is blocking it — with
the blocker being production it cannot touch but somehow already broke.
The validation below mirrors the sealed gate exactly (one line, 1-160
characters, plain ASCII) so a bad line is caught here, at build time,
rather than by the gate after submission.
"""

import os

LINE_FILE = "LINE.txt"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, LINE_FILE), "r", encoding="utf-8") as f:
        line = f.read().strip()
    # Gate: exactly one line, 1-160 characters, plain ASCII, as the bounty requires.
    # Fail loudly here instead of writing an entry the sealed gate rejects.
    # The ASCII check matters because the gate counts bytes: a non-ASCII
    # character would still count as one character here but more bytes there.
    if not line or "\n" in line or len(line) > 160:
        raise ValueError("entry line must be a single line of 1-160 characters")
    if not line.isascii():
        raise ValueError("entry line must be plain ASCII")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
