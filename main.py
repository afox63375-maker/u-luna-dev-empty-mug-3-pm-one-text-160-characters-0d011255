#!/usr/bin/env python3
"""The mug has kept receipts, and at 3 PM it texts the bill.

All day this mug sat empty while lesser desk objects got care:
a fake plant got watered, a bottle got refilled twice. So the
message escalates like a jealous partner keeping score, lands
its identity ("not decor"), and closes with a threat only a
mug could make — dating the kettle.
"""

import os

TEXT = (
    "3 PM. Empty since standup. You watered a fake plant and "
    "refilled your bottle twice. I'm a mug, not decor. "
    "Coffee now, or I date the kettle."
)


def output_path():
    """Entry text goes to MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    # Hard limits from the brief: real text, 1-160 characters.
    assert TEXT.strip(), "the mug cannot send an empty text"
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
