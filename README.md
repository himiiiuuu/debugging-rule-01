# The One-Sentence Debugging Rule

[![Make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/himiiiuuu/debugging-rule-01/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/himiiiuuu/debugging-rule-01/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One debugging rule, in a single sentence, for developers and AI coding
agents. It names a real trap — a call that reports success while
silently doing nothing — and hands over a concrete move: stop trusting
the status code and check the actual result. Built for the bounty
[The One-Sentence Debugging Rule](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
on [make.fun](https://make.fun).

## The rule

> If a call returns success but nothing changed, stop trusting the status code: log the actual result and row count, because a silent no-op is the bug itself.

156 characters — inside the 1–200 character gate, one sentence.

## How it works

`main.py` (Python 3, standard library only) writes the rule to
`/output/entry.txt`. No network, no secrets, no input files.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
