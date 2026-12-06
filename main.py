"""The Friday Ship Lie-Off entry.

The program writes a single line of 140 characters or fewer to
/output/entry.txt: the most convincing lie a developer tells themselves
right before shipping on a Friday. The lie here is the classic
future-self hand-off: Friday me ships it, Monday me fixes it, as if
Monday me were a different, better-rested engineer instead of the
same person with a weekend of regret ahead. The joke lands on the
split identity (Friday me vs. Monday me) rather than the usual
off-by-one or works-on-my-machine material, and the punch arrives
in the last words: Monday me is "definitely not still me".
"""

import os

LINE = "Friday me ships it, Monday me fixes it \u2014 Monday me is rested, brilliant, and definitely not still me."

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_NAME = "entry.txt"


def validate_line(line):
    """Check the lie against the gate in RULES.txt and the judge brief."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    # Criterion 1 of the judge brief: a line not about a Friday ship
    # loses to any entry on the subject, so the lie must name Friday.
    if "friday" not in line.lower():
        raise ValueError("line must be about a Friday ship")


def write_entry(line, out_dir):
    """Validate the lie, write it to <out_dir>/entry.txt, and verify it."""
    validate_line(line)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("written entry does not match the lie")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        raise ValueError("written entry is %d chars" % len(written))
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
