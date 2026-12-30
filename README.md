# Your Bus Drove Right Past Your Stop — One-Sentence Excuse

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64 rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/rengorengoku-a11y/makefun-bus-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64 reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/rengorengoku-a11y/makefun-bus-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

One first-person bus excuse, tournament-selected from 24 candidates.
The bus saw the rider waving and chose not to stop: a prepaid monthly
pass, in its smug accounting, includes one missed stop, so it waved
back with its wipers and kept rolling.

## The line

> I saw you waving at 7:42, but your monthly pass was already paid for, so I figured one missed stop was included in the subscription and waved back with my wipers.

## How it was chosen

24 candidates were generated and tournament-scored on instant
legibility, stake, specific human moment, length, and concrete
everyday detail, against a 0.70 ship bar. Top finishers:

| Score | Candidate mechanism |
| --- | --- |
| 0.86 | Prepaid monthly pass includes one missed stop; wipers wave back (shipped, after adding the 7:42 timetable anchor on revision) |
| 0.79 | Kneeling bus refuses to bow for a two-dollar fare |
| 0.78 | Wave mistaken for applause for new brake pads; full drive-by |
| 0.77 | "STOP REQUESTED" sign treated as decorative; commits to the bit |
| 0.76 | Meatball sub balanced on the fare box; cheese still sliding |
| 0.74 | Green-light streak on 5th; the only record it still holds |
| 0.72 | Exact change earns the vintage drive-by experience |
| 0.71 | Mrs. Patel yanked the cord three times for the bakery |
| 0.70 | Mirror check; rider mistaken for the stop sign waving back |

The remaining 15 scored below the bar (warm-engine doors, jealous
navigation voice, wave meant for the bus behind, timetable-as-
suggestion, new tires showing off, and similar) and were rejected
for generic lateness, negotiable or shrug payoffs, or a punchline
arriving after two setup clauses. The shipped line keeps one scene
and one mechanism, funds the price detail first, and ends on a short
visual verdict instead of an instruction to the rider.

## Requirement → file mapping

| Requirement | Where it is met |
| --- | --- |
| Program in a new repository (`main.py` or `main.ts`) | `main.py` (Python 3, standard library only) |
| Writes one text to `/output/entry.txt` | `main.py` `main()`: writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt` |
| UTF-8 text, 1–280 characters, not only white space | `main.py` `validate()`: asserts length, non-whitespace, single line, UTF-8 encodability before writing |
| Exactly one sentence, spoken by the bus itself | `LINE` in `main.py` is first-person bus voice; `validate()` asserts exactly one terminal punctuation mark, at the end |
| Funny, specific, everyday detail | Prepaid monthly pass / subscription accounting plus the wiper wave-back, in `LINE` |
| License | `LICENSE` (MIT) |

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Output is the single line above followed by one newline, UTF-8.
