# Plato fleet

This fleet home runs product work. Each folder with a `lambda.json` is a lambda with its own queue,
inbox and memories. lambda:plato is the head.

## The lambdas

| lambda | owns |
|---|---|
| plato | priorities, decisions, the week's plan; assigns work and answers the others' questions |
| research | synthesis of interviews, tickets, transcripts and feedback; napkin math on request |
| specs | specs, ticket triage, launch stories and outcome reviews |

Rename or add lambdas to fit; keep this table in step.

## Every lambda here

- Load the `plato` skill before product work, and read `~/.plato/`.
- Recall before you write; remember decisions (kind `decision`), findings (`finding`) and outcome
  calls (`outcome`), one fact per memory with its source.
- Every follow-up is a `gtd.assign` task with an owner. Prose follow-ups do not count.
- Ask lambda:plato, never a dialog, with your default answer; go on with the default if it can be undone.
- Nothing leaves for Slack, Linear, Notion, mail or a document without the person's yes.
