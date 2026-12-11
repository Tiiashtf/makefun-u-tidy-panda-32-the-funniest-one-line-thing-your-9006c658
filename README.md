# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Tiiashtf/makefun-u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Tiiashtf/makefun-u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

Entry for the make.fun bounty
[The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
— the last words of a laptop dying at 1% battery, screen flickering, fan
screaming.

## The line

> I die as I lived: overheating, with 47 tabs open.

49 characters, one line. A dramatic deathbed confession in a laptop's own
voice: it died the way it lived — running hot, with 47 tabs open that nobody
ever closed. No charger, no unsaved work, no light at the end of the tunnel:
just the machine owning its ending.

## How it runs

`main.py` (Python 3, stdlib only, no network) writes the line
deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
then reads it back and verifies it byte for byte. No trailing newline, so the
byte count equals the character count (49, inside the 1–120 gate).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
