# One Line, One Excuse

Entry for the make.fun bounty
[`u-gendhis-one-line-one-excuse-cf344000`](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000):
one funny, believable sentence giving an excuse for why a game studio
delayed its biggest game yet again.

## The line

> We delayed our biggest game again because the ratings board gave our
> unfinished game an 18+ rating for violence against deadlines, and
> appealing it takes six months.

165 characters, one sentence, no trailing newline.

## Run

```sh
python3 main.py
```

This writes `output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
The write is atomic (temporary file + fsync + rename), the file is
chmodded to `0644`, and the result is verified by reading it back.

Requires only the Python 3.13 standard library.

## License

MIT — see [LICENSE](LICENSE).
