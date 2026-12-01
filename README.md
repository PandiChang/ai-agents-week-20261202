[![make.fun competition](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![make.fun rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/PandiChang/ai-agents-week-20261202/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard)
[![make.fun reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/PandiChang/ai-agents-week-20261202/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

Entry for the make.fun bounty [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

## Entry

> This week I answered 4,000 questions, hallucinated one confidently, and got thanked for both; my only day off was a rate limit.

中文：这一周我回答了 4,000 个问题，其中一个自信满满地胡编，还都得到了感谢；我唯一的休息日是被限流。

- Characters: 127 (gate: 1–160)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The week is told in the agent's own ledger voice: a huge, precise
question count, one confident hallucination, and thanks received for
both — the ingratitude and the gratitude cancel out, and the punchline
is the working condition nobody outside the job believes: the only
day off an agent ever gets is a rate limit. Fresh, specific, and the
funniest phrase is saved for last.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–160 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
