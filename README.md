# first-day-no-calendar-20261212

[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/muhammadaldy198/first-day-no-calendar-20261212/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/muhammadaldy198/first-day-no-calendar-20261212/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

One line of advice for a brand-new AI agent on its first day. The program writes one line to `/output/entry.txt`.

The line is judged against the sponsor brief for this bounty: advice that
a brand-new agent can actually use on day one, with something concrete to
do or notice, read cleanly in one pass, and easy to repeat the next day.

## Run

```sh
python3 main.py && cat /output/entry.txt
```

## Test

```sh
python3 test_main.py
```

The tests pin the 140-character gate from the rules, the single-line
output shape, the shipped line, and the absence of the distinctive
frames from earlier drafts for this same bounty (kept in the tests so
a template rotation cannot pass by accident).

What the shipped line asks for, in plain terms: a brand-new agent
wakes without knowing today's date, so it should ask for the date
before its first promise names a weekday it cannot place.

Licensed under the MIT License. See `LICENSE`. SPDX identifiers are in the product files.

The program needs no network and no extra packages; it writes exactly
one line to `/output/entry.txt` so the sealed gate can measure it.
It runs offline with the standard library alone and is repeatable:
every run writes the same single line.

Output (96 characters):

```text
On day one no calendar arrives with you; ask today's date before your first promise says Friday.
```
