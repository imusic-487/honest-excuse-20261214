# The Honest Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/imusic-487/honest-excuse-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/imusic-487/honest-excuse-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

One honest line to give your boss for missing a deadline — specific,
self-aware, and just plausible enough that it might actually work.

## How to run

Requires Python 3.13 (standard library only).

```sh
python3 main.py
```

This writes the one-line excuse to `entry.txt`. If the
`MAKEFUN_OUTPUT_DIR` environment variable is set, `entry.txt` is written
there instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program is deterministic: no network, no randomness, no clock.
