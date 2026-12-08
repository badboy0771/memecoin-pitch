# ReplyAllCoin ($RALL) — One-Line Memecoin Pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/badboy0771/memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/badboy0771/memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the [One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) bounty on [make.fun](https://make.fun).

## The pitch

> ReplyAllCoin ($RALL) pays you one token for every company-wide email you almost sent — and the chain has never once been CC’d.

## The coin

ReplyAllCoin is a memecoin for the most dangerous button in office life:
"Reply All". Its monetary policy is an act of restraint. Hover over
reply-all on a company-wide thread, take a breath, close the tab instead —
the chain mints you one $RALL. The punchline only lands on this coin:
a chain that is itself afraid of being CC'd.

Tokenomics, stated with a straight face:

- **Emission:** 1 $RALL per company-wide email you almost sent.
- **Burn:** every reply-all actually sent burns the sender's whole stack.
- **Supply cap:** unlimited, because restraint is infinite and nobody
  in this office has ever exercised it.
- **Governance:** holders vote on which threads get locked forever.

## Why this angle is fresh

The field is crowded with sleep coins, meeting coins, refund coins,
kitchen-drawer coins and coins that wait on hold with customer support.
Nobody pitched the coin that pays you for the email you did *not* send.
The name and the pitch need each other: a coin called ReplyAllCoin can
only be about the email you almost sent to everyone, and the hook —
"the chain has never once been CC'd" — doubles as a slogan you can
repeat the next day.

## How it works

`main.py` writes that single sentence to `/output/entry.txt` (126 characters, one line, UTF-8). It validates the entry against the bounty gate first: 1–160 characters, not whitespace only, single line, and naming the coin.

Run it:

```sh
python3 main.py
```

## Repo layout

- `main.py` — the entrypoint; builds the pitch from its parts, validates
  it against the gate, and writes `/output/entry.txt`.
- `prompt.txt` — the prompt this entry was built under.
- `LICENSE` — MIT.
