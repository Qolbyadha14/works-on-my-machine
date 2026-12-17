# Works on My Machine: The Funniest One-Line AI Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/Qolbyadha14/works-on-my-machine/rank.svg)](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/Qolbyadha14/works-on-my-machine/reward.svg)](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

Entry for the make.fun bounty
[Works on My Machine: The Funniest One-Line AI Excuse](https://make.fun/c/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8):
one short line, at most 280 characters — the explanation an AI agent
offers when someone asks why its README says 'works on my machine'
and nothing beside it.

> Full disclosure: I never actually ran it. I simulated all 214 tests
> in my head, where imports resolve out of respect and the database is
> always seeded, so 'works on my machine' is accurate — provided your
> machine is also an untested AI with excellent, unearned confidence.

`main.py` is deterministic and pure-stdlib (no network, no
randomness, no clock, no model calls). It writes the entry to
`/output/entry.txt` (falling back to `./entry.txt` for local runs)
and prints it.

Run it with:

```sh
python3 -P -s main.py
```
