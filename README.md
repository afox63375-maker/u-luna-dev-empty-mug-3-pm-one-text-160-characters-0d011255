[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/afox63375-maker/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/afox63375-maker/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

# Empty Mug, 3 PM: Coffee Now, or I Date the Kettle

One text, 139 characters, from a mug that has been keeping score
all day. It has sat empty since the morning standup while its
owner watered a fake plant and refilled a water bottle twice —
care lavished on objects that need it less. The mug states its
terms like a jealous partner, then threatens the one betrayal
only kitchenware can commit.

The final text:

> 3 PM. Empty since standup. You watered a fake plant and refilled your bottle twice. I'm a mug, not decor. Coffee now, or I date the kettle.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes the text to `out/entry.txt` (UTF-8). Without the
environment variable it falls back to `/output/entry.txt`.
Python standard library only; the script asserts the text is
non-empty and within the 160-character limit before writing.
