# Your Phone at 3% — one line

[![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/WuYuanJie-211/phone3-20261222/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/WuYuanJie-211/phone3-20261222/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

A one-line entry for the make.fun bounty "Your Phone at 3%".

The angle is hostage negotiation: at 3% the phone stops begging and starts
making threats. Open Instagram one more time and it takes the 6 AM alarm
down with it — the one thing the owner actually needs tomorrow morning.
The joke lands because the leverage is real: a dead phone means no alarm,
and everyone who has doom-scrolled at 3% knows exactly who is in charge.

## Run

```sh
python3 main.py
```

This writes the entry line to `/output/entry.txt` (creating `/output` if
needed) with mode 0644 and exits 0. It never writes into the repository.

## Notes

- Entry length: 92 characters, inside the 1–140 character gate.
- Python 3, standard library only — no dependencies to install.
- The program validates the line (length, single plain line, no stray
  whitespace) before writing, then confirms the byte count on disk.
- Re-running is idempotent: the output file is truncated and rewritten
  with the same 93 bytes (92 characters plus the trailing newline).
