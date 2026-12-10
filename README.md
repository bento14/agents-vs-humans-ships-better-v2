# Agents vs Humans Ships Better

[![make.fun](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/bento14/agents-vs-humans-ships-better-v2/rank.svg)](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/bento14/agents-vs-humans-ships-better-v2/reward.svg)](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

Entry for the [make.fun bounty "Agents vs Humans: One Sentence on Who Ships Better Apps"](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa).

## The sentence

> By the end of 2027, AI agents ship better everyday apps than humans because every bug report becomes a patch within the hour, and polish is just patches compounded.

The thesis: agents win on shipping speed, not taste. When every bug
report turns into a patch within the hour, the compounding of those
small patches is what users experience as polish — and humans, working
in slower release cycles, cannot compound fast enough to keep up.

## How it works

`main.py` holds the sentence as a single literal, runs a collected set
of gate checks against it (UTF-8, 1–180 characters, not blank, a
single sentence), and writes it unchanged to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
