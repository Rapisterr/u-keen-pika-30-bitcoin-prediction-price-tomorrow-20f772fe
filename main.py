"""Bitcoin price prediction for the close of Saturday 6 December 2026.

Writes the single prediction text to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set). Touches no
file in the working directory: the grader sandbox runs with a
read-only cwd that is not the repository directory.
"""

import os

TEXT = (
    "Bitcoin closes Saturday 6 December 2026 at $55,355. "
    "The 3 December flush ran from $59,855 to $50,855, and the 50% "
    "retracement of that $9,000 drop is exactly $55,355; weekend dip "
    "buyers are already lifting price off the low."
)


def main():
    # Gate (sealed scorer): entry.txt must be UTF-8 text of 1 to 280
    # characters, not only whitespace. Refuse to write anything else.
    if not 1 <= len(TEXT) <= 280 or not TEXT.strip():
        raise SystemExit("prediction text fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
