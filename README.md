# The Printer Excuse Open

[![competition](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/pumagin/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/rank.svg)](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/pumagin/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/reward.svg)](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A small program for [The Printer Excuse Open](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8): it writes one excuse line — the funniest reason the printer never works exactly when you need it most — to `entry.txt`.

## Run

```sh
python3 main.py
```

This writes `out/entry.txt` (or wherever `MAKEFUN_OUTPUT_DIR` points;
an absolute value is used as-is, a relative one resolves from the repo
root). `MAKEFUN_INPUT_DIR` is read if present but the excuse does not
depend on it. The program is deterministic, uses no network, and never
deletes the output directory.

## The line

> The HP in room 204 just ate my boarding pass forty minutes before my flight and blinked at me like a cat that knocked a glass off the table.

140 characters — inside the competition's 1–160 character gate.

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
