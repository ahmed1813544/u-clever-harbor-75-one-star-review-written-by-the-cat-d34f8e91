"""One-star review, written by the cat, of its owner's work-from-home setup.

Writes the review (125 characters, 23 words) to entry.txt. Fully
deterministic: the same bytes on every run, no network, no randomness.
"""

import os

REVIEW = "One star. He stole my sunbeam for meetings, types on my keyboard, and sits in MY chair. The cardboard box had better service."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)

if __name__ == "__main__":
    main()
