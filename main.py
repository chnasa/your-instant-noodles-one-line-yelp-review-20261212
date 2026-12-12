#!/usr/bin/env python3
"""Write the one-line Yelp review (196 chars) to the entry output file.

The review is written verbatim, with no trailing newline, to
/output/entry.txt, falling back to ./output/entry.txt when /output is
not writable, and is also printed to stdout.
"""

import os

LINE = (
    "One star, would not be stood up again: he set two plates, lit the "
    "good candle, got 'can't tonight' at 7:41, blew it out, and tore my "
    "flavor sachet open for the empty chair. I was the date he kept."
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
