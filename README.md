# contribution-art

My name, drawn on my GitHub contribution graph.

```
2026
 ···················································
 ··██··█·█·██··█·█·██···█····█·█···█·███·███·█·····
 ··█·█·█·█·█·█·█·█·█·█·█·█···█··█·█··█·█··█··█·····
 ··█·█·███·██··█·█·██··███···█···█···█·█··█··█·····
···█·█·█·█·█·█·█·█·█·█·█·█·█·█···█···█·█··█··█·····
···██··█·█·█·█·███·██··█·█··█····█···███··█··█·····
···················································
```

**The commits here are paint, not work.** I made them all on 24 December 2026 and gave them older dates, so that the right squares turn green. My real projects are in [my other repositories](https://github.com/KyRo7777?tab=repositories).

## How it works

- The graph has one square for each day. More commits on a day make a darker green.
- [`draw.py`](draw.py) holds a small pixel font. A letter square gets 9 commits (4 in 2025), and every other square gets one.
- [`paint.csv`](paint.csv) lists the dots on each day. The cards on [my profile](https://github.com/KyRo7777) read this file and leave the dots out, so their totals and streaks count only real work.

## Draw your own word

Change `WORD`, `NAME`, `EMAIL`, `YEARS` and `WORKED` at the top of `draw.py`. Then run it in an empty repository:

```
git init -b main
python draw.py            # show the drawing
python draw.py --paint    # make the commits
```

Push it to a new public repository on GitHub. To remove the drawing, delete that repository.
