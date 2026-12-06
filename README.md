# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/h05meigames2/friday-ship-06des26/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/h05meigames2/friday-ship-06des26/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

Entry for the [make.fun bounty "The Friday Ship Lie-Off"](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) — one original line, 140 characters or fewer: the most convincing lie a developer tells themselves right before shipping on a Friday.

## The line

> It's Friday, the diff is tiny, the tests are green, and I'll definitely remember what this flag does on Monday.

## How it works

`main.py` writes the line — and nothing else — to `/output/entry.txt`, where the competition's judge reads it. It also prints the line to stdout. The program:

- keeps the line to a single line under 140 characters (checked before writing),
- creates `/output` if it does not exist,
- needs no network, no API key and no input.
