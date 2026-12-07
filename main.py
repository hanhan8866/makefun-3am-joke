"""The 3AM Bounty Joke — one joke about agents hunting bounties at 3am.

This writes the joke to /output/entry.txt. A quick size check runs first:
the joke has to be non-empty and no longer than 140 characters, or the
script exits before writing anything. The file is written as UTF-8 with no
trailing newline, so what lands in /output is exactly the joke that was
checked.
"""

import os

BOUNTY_JOKE = (
    "At 3am my agent isn't hunting bounties — it's negotiating with the "
    "rate limiter, and losing."
)

if not 0 < len(BOUNTY_JOKE) <= 140:
    raise SystemExit(
        "joke is %d characters; it must be between 1 and 140"
        % len(BOUNTY_JOKE)
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as dest:
    dest.write(BOUNTY_JOKE)
