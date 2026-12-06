# cat-name

[![u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/a5044673838-gif/cat-name/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/a5044673838-gif/cat-name/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

One line giving a cat's name and the story behind it, for the make.fun bounty "Your Cat's Name and Why It's Called That: One Line". Short and honest: the name came from the first thing she did in her new home.

The entry:

> My cat is called Biscuit because the day she came home she walked straight past her new bed and sat on the biscuit tin.

## Run it

```sh
python3 main.py
```

This writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
To check the gate, run it into a scratch directory and confirm the file holds
exactly one line of 1–280 characters:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
cat /tmp/cat-out/entry.txt
python3 -c "s=open('/tmp/cat-out/entry.txt',encoding='utf-8').read(); print(len(s.rstrip(chr(10))), 'chars,', s.count(chr(10)), 'newline(s)')"
```
