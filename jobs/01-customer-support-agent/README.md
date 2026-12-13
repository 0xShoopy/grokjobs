# 01 · Customer Support Agent

**Category:** Support

**What the bot does:** it answers tickets from your help docs and past replies, escalates the rest.

## Routines

| When | What |
|---|---|
| every 15 min | draft replies to new tickets from the docs and past answers |
| on a new 1-star review | draft a reply and open a ticket |
| Friday 16:00 | top 5 questions this week + doc gaps |

## Asks before

Sending replies to customers, refunds.

## Still yours

Angry customers, refunds, edge cases.

## Prompt

Paste [`prompt.txt`](prompt.txt) into your Grok Bot, or send it:

```text
Set yourself up as my Customer Support Agent from github.com/0xShoopy/grokjobs/tree/main/jobs/01-customer-support-agent
Read prompt.txt there and follow it.
```
