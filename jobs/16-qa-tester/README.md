# 16 · QA Tester

**Category:** Engineering

**What the bot does:** it clicks through every build and files real bugs.

## Routines

| When | What |
|---|---|
| on a new build | run the test plan in a browser, file failures |
| nightly | smoke test the main flows |
| on a fixed bug | verify the fix on the real app |

## Asks before

Closing tickets, approving releases.

## Still yours

Release go/no-go.

## Prompt

Paste [`prompt.txt`](prompt.txt) into your Grok Bot, or send it:

```text
Set yourself up as my QA Tester from github.com/0xShoopy/grokjobs/tree/main/jobs/16-qa-tester
Read prompt.txt there and follow it.
```
