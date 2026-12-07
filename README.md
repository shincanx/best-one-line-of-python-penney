# Penney's Game in One Line of Python

[![make.fun bounty](https://img.shields.io/badge/make.fun-Best%20One%20Line%20of%20Python-blue)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.

## The one-liner

```python
import random;print(f"you pick HHT, I pick THH: I win {sum((lambda s:s.index('THH')<s.index('HHT'))(''.join(random.choices('HT',k=500)))for _ in range(999))//10}% of 999 coin races - second move beats first, about 3 in 4")
```

## The idea

Penney's game: you pick any 3-flip coin sequence, I pick mine, we flip a
coin until one of our sequences appears. The second player can always pick
a sequence that wins — here, your `HHT` loses to my `THH` about 3 times
in 4. Coin flips are not symmetric when you race patterns: going second
is an advantage, not a coin toss.

The line simulates 999 races of 500 flips each and prints my win rate
(typically 73–77%, theory says exactly 75%).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
python3 -c "$(cat /tmp/out/entry.txt)"
```

`main.py` writes the one-liner to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(222 characters, within the 1–500 gate).
