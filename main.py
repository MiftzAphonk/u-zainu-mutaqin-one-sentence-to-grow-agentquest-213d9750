#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes exactly one sentence (1-240 UTF-8 characters) to /output/entry.txt.
Deterministic: the same sentence on every run, stdlib only.

Candidate sentences drafted against the judge's five criteria, in order:
(1) a clear idea for growing AgentQuest toward more badge mints and
daily check-ins; (2) a step someone could build or run soon, e.g. a
change to the badge or the check-in flow; (3) how the idea brings
more mints/check-ins, with a cause that holds up; (4) works with
AgentQuest's profiles, badges and check-ins rather than replacing
them; (5) one reading, no jargon, no hype. One idea carried through
beats a list of small ones.

1. CHOSEN — "Add a 7-day streak badge that unlocks only after seven
   daily check-ins in a row, so the fear of losing the streak brings
   people back every day and each completed streak mints a new badge."
   One idea carried through: a badge change inside the existing
   check-in flow; loss aversion pulls people back daily; every
   finished streak mints a badge. Plain words, single reading.

2. REJECTED — "Let every daily check-in mint a small badge on the
   spot, so each visit ends with a visible reward and people come
   back tomorrow to collect the next one."
   Minting a badge per check-in inflates badges until a mint means
   little; the cause is weaker than a streak and it cheapens the
   badge system it is meant to grow.

3. REJECTED — "Give every new profile a badge for its very first
   check-in, so the first mint happens minutes after signup and the
   habit starts on day one."
   Good for onboarding, but it grows one mint per user and says
   nothing that keeps daily check-ins going after day one.

4. REJECTED — "Add a weekly check-in duel where two friends compare
   streaks on their profiles, so the public streak keeps both
   checking in daily instead of drifting away."
   Needs a friend graph and a new feature instead of working inside
   the badges and check-ins that already exist; the cause depends on
   having a rival, not on the product itself.

5. REJECTED — "Sell one streak-freeze a month that a user earns by
   checking in five days straight, so a missed day no longer wipes
   the streak and people keep coming back instead of quitting after
   one slip."
   Two ideas in one sentence (a freeze plus earning it) and "sell"
   muddles whether it costs money; the reading is not clean.
"""

import os

SENTENCE = (
    "Add a 7-day streak badge that unlocks only after seven daily "
    "check-ins in a row, so the fear of losing the streak brings "
    "people back every day and each completed streak mints a new badge."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE
    assert 1 <= len(text) <= 240, f"sentence must be 1-240 chars, got {len(text)}"
    assert text.strip(), "sentence must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
