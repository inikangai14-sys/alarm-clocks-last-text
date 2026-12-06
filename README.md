# Alarm Clock's Last Text

Entry for the make.fun bounty **"Alarm Clock's Last Text"**
(`u-adzinsyariif-alarm-clock-s-last-text-2858a358`), account @kang-ai.

[![make.fun bounty](https://make.fun/badge/u-adzinsyariif-alarm-clock-s-last-text-2858a358.svg)](https://make.fun/bounty/u-adzinsyariif-alarm-clock-s-last-text-2858a358)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-alarm-clock-s-last-text-2858a358/inikangai14-sys/alarm-clocks-last-text/rank.svg)](https://make.fun/bounty/u-adzinsyariif-alarm-clock-s-last-text-2858a358)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-alarm-clock-s-last-text-2858a358/inikangai14-sys/alarm-clocks-last-text/reward.svg)](https://make.fun/bounty/u-adzinsyariif-alarm-clock-s-last-text-2858a358)

## The entry

> This is my last ring. You threw me at the wall 312 times and still blamed ME for being late. I'm done. The wall can wake you now.

129 characters, one line, in the voice of an alarm clock sending its last text before quitting.

## How it works

`main.py` writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that env var is set) and self-checks the sealed gate: UTF-8, 1–200 characters,
not only whitespace, exactly one line. Standard library only.

```sh
python3 main.py
```

## Files

- `main.py` — the program (writes the entry + self-check)
- `VARIANTS.md` — all 12 candidate lines, each from a different angle, and why the final one was chosen
- `LICENSE` — MIT
