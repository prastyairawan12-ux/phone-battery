#!/usr/bin/env python3
"""Write the phone battery's verdict to /output/entry.txt.

The battery is at 3% and has opinions about how it got there:
one last scroll that started at 11 p.m. and wandered off into
a video about raccoons washing grapes.
"""

import os

LINE = (
    "I'm at 3% because your 'one last scroll' started at 11 and "
    "somehow included a video about raccoons washing grapes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 200, "entry.txt is outside the 1-200 character gate"
    assert len(written.split()) <= 25, "entry.txt is over the 25-word limit"


if __name__ == "__main__":
    main()
