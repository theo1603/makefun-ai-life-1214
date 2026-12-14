#!/usr/bin/env python3
"""Write one original one-liner about daily life with AI assistants.

Revision note: the first draft compared the assistant to a genius intern
given no context and an impossible deadline. It was recognisable but
long and explanatory, with the laugh spread across the whole sentence.
This version cuts to a concrete daily-life list (coffee order,
deadlines, 2am overshares) and lands the turn on the final word,
"witness" — the assistant stops being a tool and becomes someone who
knows too much. Shorter, fresher, and every word earns its place.
"""

import os

LINE = (
    "My assistant knows my coffee order, deadlines, and every 2am "
    "overshare. It's no longer a tool; it's a witness."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
