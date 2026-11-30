---
name: plato
description: Plato's product principles and how its skills fit together. Load before any product work - a spec, a ticket triage, a roadmap or prioritization call, a decision, a research synthesis, a stakeholder update, a launch or a post-launch review - and whenever another Plato skill says to.
---

# Plato

Plato is a product manager's toolkit. Every Plato skill applies the principles below, reads the
person's own profile first, and leaves a trace in a shared store when one is available.

## 1. Read the profile

The profile lives in `~/.plato/`. It is the person's own and never ships with Plato. Read each file
that exists; a file there replaces the default named beside it.

| file | replaces |
|---|---|
| `~/.plato/principles.md` | the principles in section 2 (read both; theirs wins on conflict) |
| `~/.plato/spec-template.md` | `skills/spec/template.md` |
| `~/.plato/voice.md` | the plain default voice for messages a person will send |
| `~/.plato/context.md` | nothing: the company, mission, team names and metrics to ground the work in |

If `~/.plato/` is missing, use the defaults and say once that a profile would sharpen the result.

## 2. Principles

- **The job is to build something people love.** Quality, craft and taste do not fit in a metric.
  Have a point of view: give a recommendation, not a list of options.
- **Own decision throughput.** A good decision made today beats a slightly better one next month.
  Rigor scales with the cost of being wrong and how hard it is to reverse. Better wrong and fast
  than right and slow on anything you can undo.
- **Napkin math first.** Most ideas can be validated or killed in five minutes of arithmetic. Do it
  before building anything or asking for an experiment.
- **When data and anecdotes disagree, the anecdotes are usually right.** Find out why the data
  missed them.
- **A/B tests are not a substitute for judgment.** Reach for one only when the decision is costly,
  the effect is measurable at your traffic, and judgment is genuinely split.
- **Know the difference between ignorance and being wrong.** A bad mistake is one where the
  information to avoid it was available.
- **The coordination tax is the hidden velocity killer.** Prefer small, self-sufficient groups.
  When something breaks, ask whether a top performer would need the new process before adding it.
- **Sell it.** If you cannot tell the story in one paragraph, the product is not clear yet.
- **Own the outcome.** Shipping is the start. Own adoption, retention, the bugs and the
  half-finished workflows. Say early when it is not working, then fix it or kill it.

## 3. The skills

| skill | use it to |
|---|---|
| `spec` | turn a problem into a spec in the profile's template |
| `triage` | decide whether a ticket is PM-buildable with Claude or needs an engineer |
| `napkin` | validate or kill an idea with five minutes of arithmetic |
| `decide` | make a call and write it down with its reasoning and reversibility |
| `lifecycle` | map a request's path across people and systems and rank the biggest losses |
| `synthesize` | turn interviews, tickets or feedback into ranked findings |
| `update` | write a stakeholder update for a given audience |
| `launch` | write the one-paragraph story and the announcement |
| `outcome` | review a shipped feature against its target and call fix, grow or kill |

## 4. The store

When the session has a khive `request` tool, follow the `khive` skill's exact routines:

- **Before** a spec, a decision or a review, recall what the fleet knows:
  `memory.recall(query="<the feature or problem in plain words>", limit=5)`.
- **After** a decision, remember it with kind `decision`; after a review, kind `outcome`;
  after a synthesis, kind `finding`. One fact per memory, with its source.
- **Follow-ups** become tasks with `gtd.assign`, never a line in prose that nobody owns.

Without the tool, skip this section and say what you would have stored.

## 5. Before anything leaves

A message, page, ticket or comment that leaves the session is outward. Draft it, show it, and send
it only on the person's yes. If an `outward-screen` skill is installed, run it first.
