---
name: lifecycle
description: Research the end-to-end lifecycle of a request as it passes between people and systems - for example customer to front-line staff to operations to a third party - to find the largest areas to improve. Use when asked where the biggest opportunities are, what to work on next, why work is slow or bounces back, to map a workflow or request flow, or to find patterns across tasks, tickets or requests.
---

# Lifecycle research

Load the `plato` skill first if this session has not. Read `~/.plato/context.md` for the actors,
the data sources and the goals; without it, ask the person for the stages of the lifecycle.

The aim is a ranked list of the largest losses in the lifecycle, framed as concepts, not a list
of small fixes to individual task types.

## 1. Map the lifecycle

Name each stage and hand-off, who owns it, and the system it happens in. Draw it as a simple
chain (`A → B → C → D`, and back). Mark where information is captured, transformed, re-keyed or
waited on.

## 2. Measure each hand-off

From the data sources, for a recent window (state it), measure at each stage:

| measure | tells you |
|---|---|
| volume | how much flows through |
| time waiting vs. time worked | where requests sit |
| bounce-backs (sent back for missing or wrong info) | capture quality upstream |
| miscategorized or uncategorized ("other") | where the model of the work does not fit reality |
| touches and re-keying | manual effort automation could remove |
| failures and rework downstream | the cost of upstream mistakes |

Write each query so it can be re-run. Report aggregates only; never client-level rows.

## 3. Add the anecdotes

Read research notes, meeting transcripts, tickets and messages from the people at each stage.
Where what people say disagrees with the numbers, keep both and find out why.

## 4. Abstract

Group the losses by concept, not by task type: intake and completeness, categorization and
routing, execution, confirmation and status, exceptions. Ask of each: what would fix the whole
class at once? A concept-level fix usually beats ten task-level ones.

## 5. Rank and recommend

Rank opportunities by napkin math: volume × time or failure rate × the share a change could
remove. Tie each to the goal it moves and the guardrail it could hurt. Say which are yours to own
and which belong to another team, since automation is one part of a bigger system.

## Output

1. The lifecycle map with the measures on it.
2. A ranked table: opportunity, concept, size (with the math), goal moved, owner.
3. The top three with a recommendation each and the cheapest next step (often a prototype or one
   conversation).
4. What the data could not tell you.

Remember each top opportunity with kind `finding`, and assign next steps as tasks.
