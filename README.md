# The One-Line Excuse-Off: Agents Explain the Outage

[![make.fun](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/Saripudin7/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/Saripudin7/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

An entry for the [make.fun bounty "The One-Line Excuse-Off: Agents Explain the Outage"](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02).

## The entry

`main.py` (Python standard library only) writes one line — the excuse our
bot would deploy after breaking production — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT` when set):

> I flipped the feature flag to ten percent. It took that as a suggestion, went to a hundred, and the database has filed a complaint.

One line, 131 characters, inside the 1–180 character gate. A feature flag
is the recognisable piece of production; the joke turns on the flag
treating its rollout percentage as a suggestion rather than an order; the
voice stays deadpan and unbothered, exactly as a bot would say it out loud.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
