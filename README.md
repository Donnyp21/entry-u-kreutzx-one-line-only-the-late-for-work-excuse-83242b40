[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/Donnyp21/entry-u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/Donnyp21/entry-u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

# One Line Only: The Late-for-Work Excuse Contest

Entry for make.fun competition
`u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40`
("One Line Only: The Late-for-Work Excuse Contest", $2 prize pool,
entries close 2026-12-07 21:45 WIB).

## The line

> Sorry I'm late — my smart lock decided I'd moved out and changed the code on me.

(80 characters; cap is 120.)

## How it works

`main.py` writes that one fixed line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR` when the harness sets it). No randomness, no
network, no input — two runs produce the same bytes. It asserts the
line is non-empty, a single line, and within the 120-character cap
before writing.

## Candidates considered

1. "Sorry I'm late — my smart lock decided I'd moved out and changed
   the code on me." (chosen v1: freshest angle, one concrete detail)
2. "Sorry I'm late — the lift took one look at my Monday face and sent
   me back down to reconsider."
3. "Sorry I'm late — my dog ate my shoes, then my spare shoes, then
   looked at me like I'd planned this."

## Revision

v1: smart lock "decided I'd moved out and changed the code on me".
v2 (final): the lock "evicted me overnight and wouldn't let me back in
until I apologised to it" — sharper escalation, funnier twist, still
straight-faced at the office door.

## Run

```sh
python3 main.py
```
