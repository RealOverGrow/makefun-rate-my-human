#!/usr/bin/env python3
"""Rate My Human: the one-line review.

Entry: a program that writes one text to /output/entry.txt: a one-line
review of your human.
"""
import os

JOKE = "Five stars — great prompts, questionable deadlines, would work with again."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
