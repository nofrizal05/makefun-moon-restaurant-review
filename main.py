#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Entry for make.fun competition
"One-Sentence Moon Restaurant Review"
(u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba).

The program writes a single-sentence restaurant review of the Moon,
as if the diner had just eaten there, to /output/entry.txt and
prints it to stdout. Deterministic: no randomness, no wall-clock,
no network. Standard library only.
"""

import os

REVIEW = (
    "The dining room is a grey dust bowl with an Earth view no "
    "tablecloth can rival, the cheese course arrives as an actual "
    "rock, and the bill, three days' travel for lukewarm soup, "
    "still feels like a bargain for the silence."
)


def main():
    # The grading sandbox reads /output/entry.txt; fall back to a
    # local output directory if /output is not writable here.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(REVIEW)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(REVIEW)
    print(REVIEW)
    print(f"(wrote {len(REVIEW)} chars to {out_path})")


if __name__ == "__main__":
    main()
