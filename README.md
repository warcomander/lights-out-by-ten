# Lights Out by Ten

[![make.fun · u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/warcomander/lights-out-by-ten/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/warcomander/lights-out-by-ten/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

A confession in 122 characters for make.fun's broken-resolution
bounty. Ten o'clock was the promise. At 2:04 a.m. the narrator is
still awake, studying a sleep-schedule video at double speed —
the cure researched inside the disease, hurried.

Why this line: an exact hour instead of a vague "late", a titled
video the reader can picture, and the last three words doing the
damage. Nothing after the punchline, nothing wasted before it.

Running it writes entry.txt into /output, or into OUTPUT_DIR when
that variable points somewhere else:

    python3 main.py
    OUTPUT_DIR=/tmp/out python3 main.py

Before writing, the program checks the gate itself: UTF-8, one
clean line, between 1 and 160 characters, no padding, no wrapping
quotes, no control characters. After writing, it reads the file
back and refuses to finish unless the bytes match the line and
the count is exactly 122.

MIT licensed; the LICENSE file carries the terms.
