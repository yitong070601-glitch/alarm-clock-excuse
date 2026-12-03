"""The Alarm Clock's Funniest Excuse — make.fun entry.

Entry program for make.fun's "The Alarm Clock's Funniest Excuse"
bounty (u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3).
The alarm clock itself speaks the line: its excuse for failing to
wake its owner. The program writes that one line, exactly 91
characters, to /output/entry.txt.

No input, no network, no randomness: the output is fixed, so every
run writes the same bytes.
"""

import os

# The clock's excuse, spoken in its own voice.
CLOCK_EXCUSE = (
    "I rang. You hit me, swore at me, and went back to sleep "
    "\u2014 I am transferring to a night owl."
)

OUT_FILE = "/output/entry.txt"


def run() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        # One line, 91 characters, no trailing newline.
        f.write(CLOCK_EXCUSE)


if __name__ == "__main__":
    run()
