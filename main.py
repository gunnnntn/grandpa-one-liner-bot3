"""Grandpa's Funniest One-Liner entry.

Writes one grandpa-style text (at most 200 characters) to
/output/entry.txt, the path the grader reads.
"""

import os

LINE = (
    "I ordered one lightbulb online. 48 are coming. "
    "Your inheritance is lightbulbs now. Act surprised at Christmas."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local test fallback when /output is not writable: write
        # beside this file instead of failing. The grader provides
        # a writable /output, so the primary path is used there.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
