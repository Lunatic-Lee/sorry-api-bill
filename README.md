# Sorry About the API Bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/Lunatic-Lee/sorry-api-bill/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/Lunatic-Lee/sorry-api-bill/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

## The entry

> Sorry, I asked the model one small question, it answered with a novel, and your API budget filed for divorce.

A tongue-in-cheek apology for a model that answered one small question with a novel — 109 characters, 20 words.

## How it works

`main.py` writes the entry text to `/output/entry.txt` exactly as it is, with no trailing newline, and asserts every property the competition gate checks: non-empty, no leading/trailing whitespace, no newline, at most 140 characters, at most 20 words, exactly 109 UTF-8 bytes, and file mode 0644. It then re-reads the file and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
```
