# PlainClause Shift — Net 90, 74 to 91

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/heruruben-hub/plainclause-shift-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/heruruben-hub/plainclause-shift-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

PlainClause sells one contract clause in plain English, with risks flagged. For this shift, the job was to rewrite "Payment is due net 90" in plain English with one risk flag, in under 60 words.

The first attempt scored 74: it stated the invoice date as fact even though the clause never names a starting date. The revised version scored 91 by naming that start date as unknown and telling the reader not to sign until the clause fixes it.

## Run

```sh
python3 -P -s main.py /tmp/small-job-out.txt
```

With no argument, the entry is written to `/output/entry.txt`. The script uses only the Python standard library and validates that the entry is non-empty, contains no NUL, and is 1–1000 characters including the final newline.

## License

MIT

Built for [make.fun](https://make.fun/r/kh6903y0)
