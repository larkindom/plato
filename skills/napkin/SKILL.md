---
name: napkin
description: Validate or kill a product idea, target or estimate with five minutes of napkin math. Use when someone proposes a feature, sets a target, claims hours or dollars saved, sizes a market or opportunity, or asks "is this worth it", "how big is this", or "does this number make sense".
---

# Napkin math

Load the `plato` skill first if this session has not.

The goal is a verdict in five minutes, not a model. Round hard; one significant figure is enough.

## Steps

1. **State the claim as a number.** "Saves time" becomes "saves N hours a month for M people".
2. **Build it as a chain of multiplications**, one factor per line, each with its source or the
   word *guess*: who has the problem × how often × how much it costs each time × the share the
   feature actually removes × the share who adopt.
3. **Put real numbers in where they exist.** Pull them from the store, the person, a dashboard or
   a query. Mark everything else as a guess and give a range.
4. **Find the factor that decides it.** Say which guess, if wrong by 2×, flips the answer.
5. **Compare with the cost.** Engineering weeks, risk, and what else the team would not build.

## Verdict

End with one line: **worth it**, **not worth it**, or **depends on <the deciding factor>** with
the cheapest way to learn it (usually a question to one user or one query, rarely an A/B test).

Show the chain so a reader can check every line in under a minute.
