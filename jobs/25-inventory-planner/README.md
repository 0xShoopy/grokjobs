# 25 · Inventory Planner

**Category:** Operations

**What the bot does:** it forecasts stock and drafts reorders.

## Routines

| When | What |
|---|---|
| daily | items below reorder point |
| weekly | slow movers and overstock |
| on a supplier delay | impact on orders + options |

## Asks before

Placing purchase orders.

## Still yours

Supplier calls.

## Prompt

Paste [`prompt.txt`](prompt.txt) into your Grok Bot, or send it:

```text
Set yourself up as my Inventory Planner from github.com/0xShoopy/grokjobs/tree/main/jobs/25-inventory-planner
Read prompt.txt there and follow it.
```
