#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin pitch (one sentence, 135 characters)
to /output/entry.txt, where the competition's gate and judge read it.
"""

import os

ENTRY = (
    "DryerCoin ($DRYR): the memecoin backed 1:1 by the sock your dryer ate "
    "\u2014 fully audited, permanently lost, and up 400% since laundry day."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 160 characters; fail loudly if
    # the pitch ever drifts outside it instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
