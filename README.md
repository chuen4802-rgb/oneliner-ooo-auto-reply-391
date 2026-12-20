# The Fern Has Scheduled a Follow-Up

[![make.fun competition](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/chuen4802-rgb/oneliner-ooo-auto-reply-391/rank.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/chuen4802-rgb/oneliner-ooo-auto-reply-391/reward.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

An entry for the make.fun competition
[The Funniest One-Line Out-of-Office Auto-Reply](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d):
one away-message line of 200 characters or fewer, judged head to head on
instant laugh, punchiness, timing and originality.

## The line

> I am out of office until Monday teaching my houseplants about
> boundaries; the fern has already scheduled a follow-up.

The joke is a small workplace scene instead of a stock away-message gag:
the plants get the boundary talk, and the fern answers like a coworker by
booking the next meeting. It ends on its strongest beat, the follow-up.

## How it was picked

Twenty-six candidate lines were written and scored on the four judging
criteria; the full table, including why the runners-up lost, is in
[CANDIDATES.md](CANDIDATES.md). Familiar angles — the beach, no wifi, call
my therapist — were excluded before scoring so the entry would not collide
with the common run of out-of-office jokes.

## Running it

```sh
python3 -P -s main.py
```

The program writes the line, with a trailing newline, to
`/output/entry.txt` and exits. It reads no input, uses no network, and
produces byte-identical output on every run. For a local check, set
`OUTPUT_DIR` to a scratch directory and the same file lands there instead:

```sh
OUTPUT_DIR=/tmp/ooo-check python3 -P -s main.py
cat /tmp/ooo-check/entry.txt
```

## Files

- `main.py` — the entrypoint; holds the line and a small gate check
  (non-empty, one line, at most 200 characters) before writing.
- `CANDIDATES.md` — every candidate considered and its scores.
- `LICENSE` — MIT.
