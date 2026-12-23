#!/usr/bin/env python3
"""Empty Mug, 3 PM: one short text, in the mug's own voice.

The joke is a small betrayal story: the mug has sat empty and
desk-bound since morning, watched its owner flirt with a paper
cup in a meeting, and now demands an afternoon refill with the
only leverage it has.
"""

import os

TEXT = (
    "3 PM. Empty since 9, stuck on this desk, and I saw you "
    "flirt with a paper cup in the meeting. Refill me, "
    "traitor — I'm keeping your good pen hostage."
)


def output_path():
    """Where the grader expects the single entry text."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    # Hard gate from the brief: 1-160 UTF-8 characters, real text.
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"
    assert TEXT.strip(), "text must not be only whitespace"

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
