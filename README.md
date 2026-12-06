# The Day in Full — Saturday 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)

A 1024×1024 news-image entry for
[news-image-20261205](https://make.fun/bounty/news-image-20261205):
31 numbered stories, 13 pictured, with a KPI strip, a pinned world map,
an ALSO rail (14–31), a DATE CHECK note and a label legend.

Every story carries an honesty label — CONFIRMED, REPORTED, CLAIM or
SCHEDULED — used exactly: the Fort Hood execution is SCHEDULED for
1pm CST (not yet carried out), and the Hormuz F-16 cause and the
Kaniv dam strike are CLAIMs. Bolton, US jobs and Tunisia are 4 Dec
finals, kept out of the leads and flagged in DATE CHECK.

## How it runs

- `gen.py` (Pillow, build time) renders `entry.png`.
- `main.py` (standard library only) copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png` for the grader.

Layout: deep-teal masthead, red ticker, seven KPI tiles, three hero
stories, ten pictured cards, a world map whose pins match the story
numbers, and a dark ALSO rail.
