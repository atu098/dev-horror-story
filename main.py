"""The One-Sentence Dev Horror Story - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The scare is not the deletion; deletions can be undone. The scare is
# the half-second of silence while a tired brain re-reads a folder name
# and finds one word missing from it.
# Everything is set at the worst coordinate in the profession's week:
# Friday, 6 p.m., when the people who could help have left and the
# backups turn out to be a rumour the team told itself. The sentence
# never names the consequence, because every developer supplies a worse
# one from personal history - that is what makes it a horror story and
# not an incident report.
LINE = (
    "He deleted the test database at 6 p.m. on Friday, and the silence from the "
    "server room only scared him when he realized the folder had never said test at all."
)


MAX_CHARS = 200  # the competition gate: entry.txt must be 1..200 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line violates the gate: must be 1..200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
