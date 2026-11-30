# Plato

Plato is a product manager's toolkit for Claude Code. It gives Claude a point of view on product
work and a set of skills for the job: specs, ticket triage, napkin math, decisions, research
synthesis, stakeholder updates, launches and outcome reviews.

Plato runs on its own, and gets better inside a multi-session harness with a shared store (it
speaks the khive `request` tool): there, every decision, finding and outcome lands in the store, so
the next session recalls why a call was made and follow-ups become tasks someone owns.

## Install

```sh
claude plugin marketplace add larkindom/plato
claude plugin install plato@plato --scope user
```

Or from a local clone: `claude plugin marketplace add /path/to/plato`.

## Make it yours

Plato reads a private profile from `~/.plato/`. Nothing there is published; each file replaces a
default.

| file | what it holds |
|---|---|
| `principles.md` | your team's product principles, read alongside Plato's |
| `spec-template.md` | your spec template, used instead of [the default](skills/spec/template.md) |
| `voice.md` | how your messages to your team should sound |
| `context.md` | your company, mission, team names and the metrics you track |

Start from the examples in [`profile/`](profile/).

## The skills

| skill | for |
|---|---|
| `plato` | the principles and how the skills fit together; every other skill loads it |
| `spec` | a spec from a problem, ticket or prototype, in your template |
| `triage` | is this ticket PM-buildable with Claude, or does it need an engineer? |
| `napkin` | validate or kill an idea with five minutes of arithmetic |
| `decide` | make a call and record it with its reasoning and reversibility |
| `lifecycle` | find the largest improvements along a request's path across people and systems |
| `synthesize` | ranked findings from interviews, tickets and feedback |
| `update` | a stakeholder update for a given audience |
| `launch` | the one-paragraph story and the announcement |
| `outcome` | review a shipped feature and call grow, fix or kill |

Ask in plain words ("write a spec for…", "is this worth building?", "how did the launch do?") or
call one directly, such as `/plato:napkin`.

## A Plato fleet

If your harness runs several named sessions against one store, make a home with a head named
`plato` and a few PM sessions, then copy [`home/CLAUDE.md`](home/CLAUDE.md) into it.

## Checks

```sh
python3 scripts/check.py
```

It checks that every skill has a name and description and that the marketplace lists every skill.

## License

MIT
