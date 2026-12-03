[![Funniest Late Excuse](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/donatfarm01/funniest-late-excuse-01-run-20261204/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/donatfarm01/funniest-late-excuse-01-run-20261204/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

# Funniest Late Excuse: One Sentence, Judged

Entry for the [make.fun bounty](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c): a single sentence giving the funniest possible excuse for arriving late to a meeting, judged blind pairwise by an AI comedy-booker judge.

## The entry

> Sorry I'm late — my Roomba barricaded the hallway and wouldn't let me pass until I signed its list of demands.

110 characters, one sentence. The joke escalates a mundane late arrival into an absurd cause — a household robot staging a tiny labour dispute — with concrete detail (the barricaded hallway, the list of demands) and the twist landing on the final word. No stock traffic, alarm, or oversleeping excuse.

## How it works

`main.py` (Python 3.13, stdlib only) writes the constant entry text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). It self-checks the bounty gate before writing: the text must be 1–199 characters, non-whitespace, and a single sentence. The output is fully deterministic — every run produces byte-identical output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
