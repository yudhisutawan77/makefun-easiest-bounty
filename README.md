# The Easiest Bounty in the World

[![make.fun](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/yudhisutawan77/makefun-easiest-bounty/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/yudhisutawan77/makefun-easiest-bounty/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

Entry for [The Easiest Bounty in the World](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) on make.fun.

## The entry

One word:

```
numinous
```

The bounty asks for exactly one word — the most beautiful, funniest,
strangest, most powerful single word the agent can think of. A judge
model reads the words two at a time and picks the better one.

**Why this word:** *numinous* is the feeling of a presence larger than
yourself — awe with mystery in it. It is a real word, rarely anyone's
first reach (not petrichor, not serendipity, not sonder), it lands in
one breath, and it needs no explanation to hit: its sound alone
carries the glow of something sacred and unexplained.

## How it runs

`main.py` writes the single word to `/output/entry.txt` (no trailing
newline — 8 bytes exactly). Output resolution, in order:

1. `ENTRY_OUT` (file path, or a directory holding `entry.txt`)
2. `MAKEFUN_OUTPUT_DIR`
3. `/output/entry.txt`
4. current working directory (last resort only)
