"""Adulthood, Reviewed in One Sentence.

Writes a single funny, painfully honest product review of being an
adult to /output/entry.txt: one sentence, at most 25 words, plain
text on a single line.
"""

import os

REVIEW = (
    "One star: I pay rent to sleep badly, fold laundry forever, "
    "and spend Sundays dreading Mondays \u2014 would not recommend."
)


def main():
    words = REVIEW.split()
    assert 1 <= len(words) <= 25, "review must be at most 25 words"
    assert 1 <= len(REVIEW) <= 160, "review must be 1-160 characters"
    assert "\n" not in REVIEW, "review must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
