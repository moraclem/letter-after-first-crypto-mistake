# The Letter a Friend Needs After Their First Crypto Mistake

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

An entry for the [make.fun bounty "Write the Letter a Friend Needs After Their First Crypto Mistake"](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b).

## What it does

`main.py` (Python 3.13, standard library only) writes one short letter to
`/output/entry.txt`. The letter is 624 characters — inside the 700-character
gate — and is fully deterministic: the same bytes on every run.

## The letter

A short, warm letter to a friend who has just lost $400 on their first crypto
mistake. It carries one honest lesson — you bought a story, not a coin — and
ends with something to hold on to: keep the screenshot, not as a wound but as
a receipt, because the lesson doesn't expire.

Six candidate letters were drafted in `candidates.txt` and judged against the
bounty's judge brief in its stated priority order; candidate 1 was picked for
having the single sharpest, most specific lesson, then revised once for a
stronger ending.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
