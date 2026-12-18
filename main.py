"""Entry for The Funniest Excuse for Missing a Meeting.

Writes one single-sentence excuse to /output/entry.txt, where the
competition grader reads it, and prints the same line to stdout.
"""

import os

# The excuse: one English sentence, at most 20 words, meant to be
# said out loud to a boss who has just noticed the empty chair.
EXCUSE = (
    "Sorry boss, I attended this meeting so thoroughly in my head "
    "that I forgot my body was also invited."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=EXCUSE):
    """Write the excuse line to the output file, creating dirs first."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    """Write the entry file and echo the line for a quick sanity check."""
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
