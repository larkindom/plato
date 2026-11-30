---
name: spec
description: Write or update a product spec from a problem statement, ticket, customer request or prototype, using the person's spec template. Use when asked to write a spec, PRD, one-pager or project brief, to scope an initiative, or to turn a prototype into a plan for engineering.
---

# Spec

Load the `plato` skill first if this session has not.

## Steps

1. **Pick the template.** Use `~/.plato/spec-template.md` if it exists, else `template.md` beside
   this file. Keep its sections in order; drop a section only where the template says a tool omits it.
2. **Recall.** With the store available, recall prior decisions and findings about this problem.
   Read any linked ticket, prototype or research before writing.
3. **Write the overview before anything else.** One paragraph: the problem, who has it, what breaks
   down in their workflow today, and why now. No solution language. If you cannot write it without
   naming a solution, ask the person one question about the problem and stop.
4. **Run the napkin math** (the `napkin` skill) on the target before you set it. A target that
   fails the arithmetic does not go in the spec.
5. **Fill the rest.** Every decision gets its reasoning and the trade-off accepted. Every milestone
   ships something a user can use end to end. Use `TBD` for any date, baseline or owner you were
   not given; never invent one.
6. **List open questions with a straw man.** Each one names an owner and your proposed answer.
7. **Review it as the reader.** Could an engineer scope it from this alone? Could an executive
   repeat the story from the overview? Fix what fails.
8. **Publish only on a yes.** Show the draft; write to Notion, Linear or Docs only when asked. If
   `~/.plato/context.md` says where specs and prototypes go, follow it.
9. **Remember** each decision the spec settles, with kind `decision`, and assign each open
   question to its owner as a task.

## Quality bar

- The overview is about the user, not the team or the system.
- Scope says what is out as clearly as what is in.
- The primary metric could move only if the feature works; a guardrail names what must not get worse.
