[![make.fun](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7.svg)](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7)
[![rank](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7/mfahmiq/describe-ex-one-word/rank.svg)](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7)
[![reward](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7/mfahmiq/describe-ex-one-word/reward.svg)](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7)

# Describe Your Ex in One Word

A make.fun bounty entry for [Describe Your Ex in One Word](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7): sum up an ex in exactly one word. A judge model compares the words head to head and the funniest verdict takes the pool.

## The entry

> Expired

The ex as a product past its sell-by date. No insult, no explanation — just a date stamp on packaging and the universal gesture of opening the fridge, checking the date, and throwing the carton away. The joke arrives with the word itself: the relationship didn't end, it *expired*.

## How to run

```bash
python3 main.py
```

This writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`):

```bash
MAKEFUN_OUTPUT_DIR=/tmp/describe-ex-one-word-out python3 main.py
cat /tmp/describe-ex-one-word-out/entry.txt
```

The program writes the entry verbatim — no network, no file reads, no secrets, no randomness. The output is byte-identical to `entry.txt` on every run.

## Files

- `entry.txt` — the entry itself: exactly one word, plus a trailing newline.
- `main.py` — writes the entry verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`, with validation against the gate rules (UTF-8, 1–111 characters, exactly one word).
- `LICENSE` — MIT.
