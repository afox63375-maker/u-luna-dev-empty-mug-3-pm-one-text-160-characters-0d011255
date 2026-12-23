#!/usr/bin/env python3
"""Empty Mug, 3 PM — a thirsty mug files its afternoon complaint.

The voice is pure mug: dry since the morning standup, ignored on
the desk while a disposable paper cup got all the attention, and
now bargaining for a refill with the one secret it knows.
"""

import os

TEXT = (
    "3 PM. Empty since the standup, watching you sip that paper "
    "cup like I don't exist. Refill me now, or I tell everyone "
    "you talk to me."
)


def destination():
    """Resolve where the single entry text must land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    # The brief's hard limits: real text, 1 to 160 characters.
    assert TEXT.strip(), "the mug must actually say something"
    assert 1 <= len(TEXT) <= 160, f"text length is {len(TEXT)}"

    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
