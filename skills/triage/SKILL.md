---
name: triage
description: Decide whether a ticket or request is something a PM can ship with Claude doing the build and an engineer only reviewing, or whether it needs an engineer's full attention. Use when given a ticket ID or link and asked "can I build this", "does this need eng", "triage this", or which of several tickets are Claude-buildable.
---

# Triage

Load the `plato` skill first if this session has not.

## 1. Check it is still real

Read the ticket, its comments and any linked pull requests. Search for a duplicate or a merged
change that already did it. Stop and say so if it is done, duplicated, or waiting on a product
decision nobody has made: an unmade decision is the real blocker, not the code.

## 2. Score it 1 to 5

Score how confidently a PM can ship it with Claude building and one engineer reviewing.

| score | looks like |
|---|---|
| 5 | copy, config, a field or option on an existing form, a filter, a small UI fix in one place |
| 4 | a contained feature in one area that follows an existing pattern, with tests to copy |
| 3 | touches two areas or a shared component; needs an engineer to agree the approach first |
| 2 | a schema migration, a new integration, a permission change, money or client data at stake |
| 1 | architecture, performance, security, or an incident |

Lower the score one step for each: no tests nearby, unclear acceptance, a production data change,
or a third-party system you cannot test against.

## 3. Answer

Give the score and one line on why, then the call: **build it** (4-5), **build with an engineer's
sign-off on the approach** (3), or **hand to engineering** (1-2) with what the PM should still own
(acceptance criteria, edge cases, rollout). For several tickets, give a table sorted by score.

If the person wants to build, plan the change in plain words before any code, and follow the
repository's own rules for branches, pull requests and reviews.
