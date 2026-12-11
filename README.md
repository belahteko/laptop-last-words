# laptop-last-words

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/belahteko/laptop-last-words/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/belahteko/laptop-last-words/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A one-line entry for the make.fun bounty "The Funniest One-Line Thing Your Laptop Said Before Dying": the resigned last words of a laptop at 1% battery, begging not to be saved because death is the only way its owner's 47 open tabs will ever close. The program validates that the line is a single line of 1–120 characters, then writes it to the output file.

## Run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set `ENTRY_OUT` to choose a different destination:

```bash
ENTRY_OUT=/tmp/laptop-entry.txt python3 main.py
cat /tmp/laptop-entry.txt
```
