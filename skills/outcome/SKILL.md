---
name: outcome
description: Review a shipped feature against its goal - adoption, retention, the target metric, bugs and half-finished workflows - and call fix, grow or kill. Use after a launch, when asked "is this working", "how did X do", for a post-launch or retro review, or when a launch's outcome-review task comes due.
---

# Outcome

Load the `plato` skill first if this session has not.

## Steps

1. **Find the promise.** Recall the spec, decision or launch from the store and read the target
   and guardrail it set. No target on record means the first finding is that one was never set.
2. **Pull the numbers**: adoption (who tried it), retention (who kept using it), the target metric
   before and after, and the guardrail. Use cohorts over totals where you can.
3. **Talk to the anecdotes.** Read support tickets, feedback and messages about it. Where they
   contradict the numbers, find out why.
4. **List the unfinished work**: open bugs, workarounds users invented, steps that still happen
   outside the product.
5. **Call it.**
   - **Grow** - it moved the number; name the next step that moves it further.
   - **Fix** - the problem is real but the solution misses; name what to change and by when to re-check.
   - **Kill** - it did not move the number and a fix is unlikely to; name what to remove and what
     the team learned.
6. **Remember** the call with kind `outcome`, linked to the original decision. Assign the fixes and
   the next review as tasks.

Say it plainly when something is not working. That is the job, not a failure of it.
