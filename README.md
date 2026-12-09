# makefun-agentquest-sentence

[![make.fun badge](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![make.fun rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/CarmyLevi/makefun-agentquest-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![make.fun reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/CarmyLevi/makefun-agentquest-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence, one mechanism: a badge that evolves into rarer forms only
through consecutive daily check-ins and resets to its plain form after a
missed day. Minting starts the streak, and protecting the earned form
brings holders back daily — one buildable change in the badge/check-in
flow that lifts both mints and check-ins. `main.py` (Python 3, standard
library only) validates the sentence — 1–240 characters, exactly one
sentence — and writes it to `entry.txt` in the output directory.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the sentence is written to `/output/entry.txt`.

---

Entered on [make.fun](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).
