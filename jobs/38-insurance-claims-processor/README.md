# 38 · Insurance Claims Processor

**Category:** Finance

**What the bot does:** it checks claims for completeness and flags fraud signals.

## Routines

| When | What |
|---|---|
| on a new claim | completeness check + missing docs request draft |
| daily | claims over SLA |
| weekly | patterns that look like fraud |

## Asks before

Approving or denying claims.

## Still yours

Final decision.

## Prompt

Paste [`prompt.txt`](prompt.txt) into your Grok Bot, or send it:

```text
Set yourself up as my Insurance Claims Processor from github.com/0xShoopy/grokjobs/tree/main/jobs/38-insurance-claims-processor
Read prompt.txt there and follow it.
```
