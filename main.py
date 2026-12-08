#!/usr/bin/env python3
"""One-Line Memecoin Pitch: ReplyAllCoin ($RALL).

The coin
--------
ReplyAllCoin is a memecoin for the most dangerous button in office life:
"Reply All". Its entire monetary policy is an act of restraint. Every time
you hover over reply-all on a company-wide thread, take a breath, and close
the tab instead, the chain mints you one $RALL. The joke only works because
the name and the pitch need each other: a coin named ReplyAllCoin can only
be about the email you almost sent to everyone, and the punchline -- "the
chain has never once been CC'd" -- only lands on a chain that is itself
afraid of being copied in.

Why this angle is fresh: the field is full of sleep coins, meeting coins,
refund coins and kitchen-drawer coins. Nobody pitched the coin that pays
you for the email you did NOT send. The pitch is delivered with a straight
face, as a real tokenomic claim (one token per almost-sent email), and the
hook doubles as a slogan: never CC'd.

The program writes exactly one sentence to /output/entry.txt, the only
file the grader reads. It validates the gate itself before writing:
UTF-8 text, 1 to 160 characters, not whitespace only, a single line.
"""

import os
import sys

# --- The coin, in parts, so the pitch is assembled, not pasted. ---------
COIN_NAME = "ReplyAllCoin"
COIN_TICKER = "$RALL"

# The claim: what the coin pays you for (a real-sounding tokenomic rule).
CLAIM = "pays you one token for every company-wide email you almost sent"

# The twist: the punchline that only this coin can deliver.
TWIST = "and the chain has never once been CC\u2019d"

EM_DASH = "\u2014"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def build_pitch():
    """Assemble the single-sentence pitch from the coin's parts."""
    return "{} ({}) {} {} {}.".format(
        COIN_NAME, COIN_TICKER, CLAIM, EM_DASH, TWIST
    )


def validate_pitch(text):
    """Check the entry against the bounty gate; return a list of problems.

    The gate: /output/entry.txt must be UTF-8 text of 1 to 160
    characters, not whitespace only. We also require a single line,
    because the entry is one sentence, and the coin's name in the text,
    because the name and the pitch must need each other.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or whitespace only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        problems.append(
            "entry is {} characters, outside {}-{}".format(
                len(text), MIN_CHARS, MAX_CHARS
            )
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if COIN_NAME not in text:
        problems.append("entry does not name the coin")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems


def write_entry(text):
    """Write the validated pitch to /output/entry.txt (the only output)."""
    problems = validate_pitch(text)
    if problems:
        for problem in problems:
            print("invalid entry: {}".format(problem), file=sys.stderr)
        return 1
    # The grader runs with cwd `/` (read-only), so write only the
    # absolute output path and never touch the working directory.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote {} chars to {}".format(len(text), OUTPUT_PATH))
    return 0


def main():
    return write_entry(build_pitch())


if __name__ == "__main__":
    sys.exit(main())
