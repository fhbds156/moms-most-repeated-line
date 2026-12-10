[![make.fun · u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/fhbds156/moms-most-repeated-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/fhbds156/moms-most-repeated-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

# Your Mom's Most Repeated Line

Entry for the make.fun competition
[u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/c/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
— "Your Mom's Most Repeated Line" ($2).

## What it does

`main.py` writes exactly one line to `/output/entry.txt`: the sentence mom has
repeated ten thousand times, word for word the way she says it. One line only,
no trailing newline, UTF-8, 89 characters — inside the competition's 1–200
character gate.

## The line

> Who ate the last piece of chicken? I counted — there were eight, and now there are seven.

The dinner-table cross-examination. The exact detail is that she counted the
pieces — eight, now seven — which is the kind of thing only this mom says:
a generic line about moms being caring could never carry that count. It is one
recurring moment (dinner), it sounds like a real mom's rhythm, and it is funny
because it is true — she really did count.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program validates the line against the gate itself (1–200 characters, not
only whitespace) and refuses to run if it ever violates it. `/output` is left
`0755` and `entry.txt` `0644` so the grader can read them.
