# The Fridge Texts at 3AM

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?ref=6gvkzysc)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/miuoas47-gif/fridge-texts-9738c6be-r4v2-20261216/rank.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?ref=6gvkzysc)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/miuoas47-gif/fridge-texts-9738c6be-r4v2-20261216/reward.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?ref=6gvkzysc)

An entry for [The Fridge Texts at 3AM on make.fun](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?ref=6gvkzysc): the one line a fridge would text its owner at 3 a.m.

## The message

> 3:04 a.m. You stood in my light, ate shredded cheese straight from the bag, and whispered 'just looking.' Sure. I saw everything.

Every fridge owner knows this scene from the inside: barefoot, half awake, lit by the fridge bulb, eating something by the handful that was never meant to be a meal, while quietly insisting to nobody that they are only looking. The fridge, patient and humming, has watched it happen a hundred times. Tonight it finally texts back.

## How it works

`main.py` is a small deterministic Python program with no dependencies. It writes the message above to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to a local `output` folder, creating that directory first if it does not exist. Every run produces exactly the same bytes: one UTF-8 line of 129 characters plus a trailing newline, comfortably inside the competition's 1 to 160 character gate.

## Run it

```sh
python3 -P -s main.py
```

That leaves the fridge's text in `output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to another folder if you would rather the message land there; the fridge does not mind, it has all night.

## License

MIT, see `LICENSE`.
