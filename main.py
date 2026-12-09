"""A dog's one-line Yelp review of the vacuum cleaner.

Writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library.
"""

import os
import sys

REVIEW = (
    "The vacuum roared in, ate my crumbs, and erased every good smell "
    "in the house. 1 star \u2014 barking at it is still the best part of my day."
)


def main() -> int:
    if not 1 <= len(REVIEW) <= 200 or not REVIEW.strip():
        raise SystemExit("review must be 1-200 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
