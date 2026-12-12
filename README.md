# Your Dog's One-Line Yelp Review of Living With You

A one-line entry for the make.fun contest **Your Dog's One-Line Yelp Review of Living With You**, a free contest with a **$2 reward**.

[![make.fun contest](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![make.fun rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/yeshen18260843523-arch/makefun-dog-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![make.fun reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/yeshen18260843523-arch/makefun-dog-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Contest page: https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde

## The entry

> ★★★★☆ — service is slow and my chewed slipper was never replaced, but she cries into my fur at 2 a.m., so I'd book again.

The entry is 121 characters long, within the 199-character limit, and is written as a single line with no trailing newline.

## How to run

Run the program with Python 3 (standard library only, no dependencies):

```bash
python3 main.py
cat /output/entry.txt
```

This creates the `/output` directory if needed and writes the entry, encoded as UTF-8 with no trailing newline, to:

```text
/output/entry.txt
```

## Validation guards

Before writing anything, `main.py` validates the entry and raises an error without writing the output file if any check fails:

- The entry must be non-empty.
- The entry must be a single line: line-feed and carriage-return characters are rejected.
- Tab characters and other control characters (code points below 32) are rejected, while ordinary Unicode characters such as `★`, `☆`, and `—` are allowed.
- The entry must be at most 199 characters long.

Only after every guard passes does the program create `/output` (if needed) and write the entry to `/output/entry.txt`.
