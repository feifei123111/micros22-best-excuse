#!/usr/bin/env python3
"""Best Excuse Wins.

Contest u-cukimbekk-best-excuse-wins-ff0b70e9.
Writes one sentence: the funniest excuse for missing a deadline.
Specific, surprising, and sayable out loud.

Candidates (one sentence each):
1. My laptop updated, restarted, and then updated again — it has now missed more deadlines than I have.
2. I finished it on time, then my cat sat on the keyboard and submitted a 400-page novel about birds instead.
3. The deadline moved, I swear — it was definitely Friday when I last checked on Tuesday.
4. My code worked, my tests passed, and then the Wi-Fi left to find itself.
5. I was locked out of my own repo by a password I set yesterday and have already forgotten.

PICK: #2 — concrete, visual, and sayable; the cat escalates a finished
job into a 400-page bird novel, which is the surprise.

Revision (round 2): "then" became an em-dash and "instead" was cut — the
pause does the comic timing, and the sentence ends on "birds". Final: 107 chars.
"""

import os

ENTRY = "I finished it on time — then my cat sat on the keyboard and submitted a 400-page novel about birds."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
