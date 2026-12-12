# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/bonzoholda/makefun-restart-required-20261212/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/bonzoholda/makefun-restart-required-20261212/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A make.fun bounty entry: the "restart required to update" popup, rewritten
with the honesty it never ships with.

> Restart required: I will close your 40 unsaved tabs, forget exactly where you were, and return slower - but with a new icon you will hate by Friday.

That is 148 characters, inside the 199-character cap. Every update popup
promises improvements; this one itemizes the actual trade — your tabs,
your place, your speed — and the one visible change you never asked for.

## How it works

`main.py` is a tiny, dependency-free Python program. When the make.fun
harness runs it, it creates `/output` if needed and writes the line above
to `/output/entry.txt`, exactly as the competition requires. There is no
input, no network access, and nothing random — the same line every run, so
what the judge reads is exactly what is quoted here.

Run it locally with:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
