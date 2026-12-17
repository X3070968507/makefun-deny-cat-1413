# Deny Everything: The Cat on the Keyboard

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/X3070968507/makefun-deny-cat-1413/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/X3070968507/makefun-deny-cat-1413/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A one-frame funny picture: a chubby orange tabby caught sitting on a
computer keyboard, staring into the camera with wide, innocent
"who, me?" eyes — while one paw is still planted firmly on the keys
and the monitor behind glows with the gibberish it just typed
(`asdfghjkl qwertyuiop zxcvbnm ...`). Dramatic desk-lamp light, dark
cozy room, comedy that reads at thumbnail size.

![Deny Everything: The Cat on the Keyboard](entry.png)

## Spec

- `entry.png` — exactly 1024×1024 PNG, under 1 MiB
- No readable words except the gibberish on the screen, no watermark

## Run

```bash
python3 main.py           # writes /output/entry.png (fallback ./entry.png), mode 0644
python3 main.py --check   # validate PNG signature / IHDR / size only
```

`main.py` validates the bundled image (PNG signature, IHDR dimensions
and CRC, ≤1 MiB), publishes it atomically via a temp file + rename,
and chmods the result `0644`.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun](https://make.fun) bounty
[Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7).
