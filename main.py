#!/usr/bin/env python3
"""Write the fridge's 3am text to /output/entry.txt.

Deterministic and stdlib only: one dry, slightly needy line every run,
stale files cleared from the output directory first.
"""
import os

ENTRY = (
    "3am. you're reading the mustard label again like it got a sequel. "
    "i'm right here.\n"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for stale in os.listdir(out):
        path = os.path.join(out, stale)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
