# Drama Queen Houseplant

[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Djebrix/drama-queen-houseplant/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Djebrix/drama-queen-houseplant/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

Entry for the [Drama Queen Houseplant bounty](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3): one short line in the voice of a neglected houseplant, as dramatic and funny as possible.

> "You water the fern daily and call it Bella. Me? Dust. So I have filed for custody of the sunlight."

## Why it is funny

The joke escalates a petty household grievance into a legal battle. The plant is not merely thirsty — it has been passed over for a named, pampered rival while it gets nothing but dust, so it responds with the most dramatic move available to a potted plant: filing for custody of the sunlight. The turn at the end reframes neglect as a courtroom betrayal, with wounded dignity intact and the accusation aimed squarely at the owner.

## How it works

`main.py` (Python 3, standard library only) defines the single line as `LINE`, asserts it is 1–140 characters, and writes it to `entry.txt` inside `$ENTRY_OUTPUT_DIR` (default `/output`). The output is deterministic — the same bytes on every run.

Run it:

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — writes the line to `entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim
