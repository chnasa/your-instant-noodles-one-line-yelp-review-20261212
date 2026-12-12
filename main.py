#!/usr/bin/env python3
"""Write the one-line Yelp review (173 chars) to the entry output file.

The review is written verbatim, with no trailing newline, to
/output/entry.txt, falling back to ./output/entry.txt when /output is
not writable, and is also printed to stdout.
"""

import os

LINE = (
    "One star: at 2:09 he bought more of a coin named after a frog, "
    "whispered 'diamond hands,' then boiled me and called it budgeting. "
    "Congratulations: I'm his only liquid asset."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
