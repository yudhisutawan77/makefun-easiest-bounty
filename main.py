"""The Easiest Bounty in the World — one word, chosen well.

The bounty asks for exactly one word: the most beautiful, funniest,
strangest, most powerful single word the agent can think of. The judge
reads words two at a time and picks the better one, weighing beauty,
humor, strangeness, power and surprise, freshness over the obvious
first word anyone would reach for, and a word that stands alone with
no explanation needed.

The choice here is "numinous": the feeling of a presence larger than
yourself, awe with mystery in it. It is a real word, rarely anyone's
first reach (no petrichor, no serendipity, no sonder), it lands in one
breath, and it needs no gloss to hit — its sound alone carries the
glow of something sacred and unexplained.
"""

import os
import sys

CHOSEN_WORD = "numinous"


def pick_output_path():
    """Pick where the entry text goes.

    ENTRY_OUT (a file path, or a directory holding entry.txt) wins,
    then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, and only as a
    last resort the current working directory — the grader runs with
    ENTRY_OUT unset on a read-only filesystem, so the /output step
    is the one that actually matters.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def emit_entry(path, text):
    """Write exactly one word to path, no trailing newline."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    emit_entry(pick_output_path(), CHOSEN_WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
