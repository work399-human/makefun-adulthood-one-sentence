#!/usr/bin/env python3
"""make.fun entry: Adulthood, Reviewed in One Sentence.

Pure Python 3 standard library. No input, no network, no randomness.
Writes one line -- a funny, painfully honest product-review-style
sentence about being an adult -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

The line must pass the competition gate: UTF-8 text, 1 to 160
characters, not only whitespace, a single line, at most 25 words.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

MAX_CHARS = 160
MAX_WORDS = 25


def word_count(line):
    """Words are whitespace-separated tokens."""
    return len(line.split())


def passes_gate(line):
    """The sealed gate: 1-160 chars, <=25 words, UTF-8, one line."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    if word_count(line) > MAX_WORDS:
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")  # raises if not encodable
    return True


# Draft reviews, written in this session. Each is one sentence in
# the voice of an online store review of being an adult: a star
# rating, a specific grown-up grievance, and a punch twist.
CANDIDATES = [
    # v1: no manual, no refund, bills never signed up for -- and the
    # reviewer keeps renewing anyway. Bills + review voice + twist.
    "One star: adulthood came with no manual, no refund, and bills I never signed up for \u2014 would not recommend, yet I keep renewing.",
    # v2: childhood's free trial ended without warning; rent buys
    # tiredness in a house you clean yourself. 25 words, at the cap.
    "Two stars because the free trial of childhood ended without warning and now I pay rent to be tired in a house I clean myself.",
    # v3: full price to be exhausted, laundry forever, called freedom.
    # Short and quotable, but the joke lands softer than v1/v5.
    "One star: being an adult means paying full price to be exhausted, doing laundry forever, and calling it freedom.",
    # v4: costs a fortune, runs on four hours of sleep, only upgrade
    # is more laundry. Sleep + laundry, tight review voice.
    "Would not recommend: adulthood costs a fortune, runs on four hours of sleep, and the only upgrade is more laundry.",
    # v5: ordered freedom, got bills, back pain, and a Sunday evening
    # spent dreading Monday like it owes me money. Sunday evenings
    # are named in the judge brief; the twist is the strongest image.
    "One star: I ordered freedom and got bills, back pain, and a Sunday evening spent dreading Monday like it owes me money.",
    # v6: paying rent to sleep badly, ironing shirts nobody notices,
    # pretending small talk is a personality. Small talk is named in
    # the judge brief, but the middle clause drags the rhythm.
    "Zero stars: adulthood is paying rent to sleep badly, ironing shirts nobody notices, and pretending small talk is a personality.",
]


def score(line):
    """Deterministic rubric, in the judge's own order.

    Review voice first: a star rating or would-not-recommend opener
    (+3). Then a real joke from a recognizable adult truth: a twist
    ending that reframes the complaint (+3 for "keep renewing" or
    "owes me money", +2 for "only upgrade" or "calling it freedom").
    Then a specific adult experience, named precisely (+2 for each
    distinct one of bills/rent/laundry/sleep/Sunday/small talk,
    capped at +4). Then brevity: a tight line under the cap (+1 at
    130 chars or fewer). Then quotability: a concrete price or
    transaction image (+1 for "full price", "costs a fortune",
    "ordered freedom" or "free trial").
    """
    points = 0
    if line.startswith(("One star", "Two stars", "Zero stars",
                        "Would not recommend")):
        points += 3
    if "keep renewing" in line or "owes me money" in line:
        points += 3
    elif "only upgrade" in line or "calling it freedom" in line:
        points += 2
    specifics = sum(1 for w in ("bills", "rent", "laundry", "sleep",
                                "Sunday", "small talk")
                    if w in line)
    points += min(2 * specifics, 4)
    if len(line) <= 130:
        points += 1
    if any(w in line for w in ("full price", "costs a fortune",
                               "ordered freedom", "free trial")):
        points += 1
    return points


def pick(candidates):
    """Pick the highest-scoring candidate that passes the gate.

    Ties break toward the shorter line, so the punch stays tight.
    """
    valid = [c for c in candidates if passes_gate(c)]
    if not valid:
        raise ValueError("no candidate passes the gate")
    return max(valid, key=lambda c: (score(c), -len(c)))


# The final line, chosen by the rubric above.
LINE = pick(CANDIDATES)


def main():
    """Write the chosen line to entry.txt."""
    if not passes_gate(LINE):
        raise ValueError("chosen line fails the gate")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d chars, %d words to %s"
          % (len(LINE), word_count(LINE), path))


if __name__ == "__main__":
    main()
