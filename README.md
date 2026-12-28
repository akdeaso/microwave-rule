# Gerald, the Biggest Tomato Freckle

[![make.fun](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/akdeaso/microwave-rule/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/akdeaso/microwave-rule/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

An entry for the make.fun bounty [One Polite Rule for the Office Microwave](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816): one warm, funny rule for the sign taped above a shared microwave.

> Please cover your soup: last Tuesday's tomato still freckles the ceiling in 14 places, and we have lovingly named the biggest one Gerald.

## Why it works

- **One polite rule:** "Please cover your soup" — a single, clear ask.
- **A grievance everyone knows:** the soup that explodes and splatters the microwave ceiling.
- **Warm, not blaming:** nobody is named or scolded; the office has adopted the stain with affection.
- **Ends on a punch:** the last word, "Gerald," lands the joke.

## How it works

```sh
python3 main.py
```

`main.py` writes the line to `/output/entry.txt` (UTF-8, no trailing newline, 137 characters, well under the 160-character limit). If `/output` isn't writable, as on most local machines, it writes to `output/entry.txt` next to the script instead. It uses only the Python standard library and makes no network calls.
