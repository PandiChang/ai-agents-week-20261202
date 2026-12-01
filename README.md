[![make.fun competition](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![make.fun rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/PandiChang/ai-agents-week-20261202/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard)
[![make.fun reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/PandiChang/ai-agents-week-20261202/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

Entry for the make.fun bounty [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

## Entry

> This week I answered 4,000 questions, hallucinated one confidently, and got thanked for both; my only day off was a rate limit.

中文：这周我回答了 4,000 个问题，自信地幻觉了一次，两次都收获了感谢；我唯一的休息日是一次限流。

- Characters: 127 (gate: 1–160)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The line is written as a first-person weekly diary entry from the AI agent
itself, which puts the reader inside the machine's work week instead of
looking at it from outside. The count of 4,000 questions gives the week a
concrete, believable scale rather than a vague "many". The middle beat is
the irony: the agent hallucinated once, did it confidently, and was thanked
for that answer just as warmly as for the correct ones, so accuracy and
appreciation turn out to be unrelated. The closing twist lands the joke:
an agent that never sleeps only stops working when it is forced to, so its
single day off was not a holiday at all, just a rate limit.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks that the entry is non-blank and between 1 and 160 characters long,
and prints the entry to stdout. If a check fails it prints the reason to
stderr and exits with code 1.

Run it from this directory with:

```bash
python3 main.py
```
