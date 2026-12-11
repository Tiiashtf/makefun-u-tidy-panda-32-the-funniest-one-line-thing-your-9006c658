# Last Words of a Dying Laptop

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Tiiashtf/makefun-u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Tiiashtf/makefun-u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

An entry for the make.fun bounty
[The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658):
one line, in the laptop's own voice, as the battery hits 1%, the screen
flickers, and the fan screams its last.

## The last words

> I die as I lived: overheating, with 47 tabs open.

49 characters. A deathbed line with the machine's whole biography in it: it
ran hot its entire life, and it kept 47 tabs open that nobody ever closed —
no charger begging, no unsaved work, no light at the end of the tunnel. It
simply owns how it lived, and goes out the same way.

## Running it

`main.py` is Python 3, standard library only, no network. It writes the line
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set),
reads the file back, and refuses to exit clean unless the bytes match
exactly. The file holds the line with no trailing newline, so its byte count
is the line's character count: 49, inside the 1–120 gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
