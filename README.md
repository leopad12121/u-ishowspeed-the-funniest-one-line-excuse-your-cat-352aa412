# The Funniest One-Line Excuse Your Cat Gave for Knocking It Over

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leopad12121/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leopad12121/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

A one-line entry for the make.fun competition "The Funniest One-Line
Excuse Your Cat Gave for Knocking It Over": the excuse a cat gave, in
the cat's own voice, at most 280 characters. The script writes the line
to `entry.txt` in the output directory (no trailing newline) and
validates it by reading it back.

## Approach

Eight candidate excuses were drafted (see `CANDIDATES.md`), each built
on a different cat move: the slow project, the staring duel, the
sunbeam deed, peer-reviewed physics, the rescue, the broken treaty,
gravity's employee, and the missing warning label.

The winner was the slow project, because it turns the accusation
around. The cat did not act on impulse — it ran an 11-day operation in
plain sight, one inch at a time, while the owner walked past the vase
40 times. The twist is "I finished our project": the owner becomes a
co-author of the crime, and the cat is not sorry, just annoyed it had
to do all the work. The stock excuses the brief warns about (gravity
did it, testing physics) were deliberately avoided.

The picked draft's vase was anonymous and the owner's complicity was
asserted rather than measured, so it was revised once: the vase became
the wedding vase, the walk-pasts got their count (40), and the line
ends on the cat's grievance, "Alone." The final line:

> I moved your wedding vase one inch a day for 11 days and you walked
> past it 40 times — I didn't knock it over, I finished our project.
> Alone.

## Run it

```bash
python3 main.py
```

By default the line is written to `/output/entry.txt`. To write it
somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
```

The script prints the line and its character count, and asserts that
`entry.txt` matches the line exactly, contains no newline, and is
within the 280-character limit.
