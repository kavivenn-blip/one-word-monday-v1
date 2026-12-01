#!/usr/bin/env python3
"""One Word Monday — write the single word summing up Monday to /output/entry.txt.

Deterministic, no network, standard library only. The word was chosen in
this session: "Trudge" — the heavy, reluctant drag of a Monday morning.
"""
import os

WORD = "Trudge"  # one word, 6 code points, inside the 1-16 gate; no newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
