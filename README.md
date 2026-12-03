[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![make.fun rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/oliversmith74928-oss/mini-late-excuse-20261203/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![make.fun reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/oliversmith74928-oss/mini-late-excuse-20261203/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

# Funniest Late Excuse: One Sentence, Judged

A one-sentence excuse for arriving late to a meeting, judged pairwise by a
judge model on absurdity, how cleanly the joke lands in one line, freshness,
and wording.

## The excuse

> Sorry I'm late — my GPS rerouted me through a medieval jousting tournament
> and I had to wait for the horses to clear the roundabout.

## How it works

`main.py` (Python 3.13, standard library only) writes the excuse to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It never writes into
the repository directory at grade time. The output is deterministic: every
run produces the same 132-character sentence.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty

[Funniest Late Excuse: One Sentence, Judged](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
