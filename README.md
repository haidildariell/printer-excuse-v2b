# The Printer Excuse Open — printer-excuse-v2b

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/haidildariell/printer-excuse-v2b/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/haidildariell/printer-excuse-v2b/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A [make.fun](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) entry for The Printer Excuse Open: a small program that writes one excuse line for the moment the printer dies with a deadline on the line.

## The entry

> It printed 40 of 41 pages, then clocked out for happy hour.

## Why this line

The excuse lands because it is a near-miss, not a total failure: 40 of 41 pages printed, so the printer did almost the whole job. The last beat — clocking out for happy hour — gives the machine a worker's attitude, which is what makes a one-line printer excuse feel true instead of just broken.

## How it works

`main.py` writes the single excuse line to `/output/entry.txt` (59 characters, inside the 1–160 gate), with no trailing newline.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
