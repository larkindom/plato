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

## Run it on a local model

`scripts/local.py` runs one skill at a time on a model in [Ollama](https://ollama.com), without
Claude Code. It needs Python 3.9 or later and nothing else.

From a clone of this repository, on a Mac with Homebrew:

```sh
ollama pull qwen3.5:4b
ln -s "$PWD/scripts/local.py" "$(brew --prefix)/bin/plato"
```

That makes `plato` a command in every folder. Keep the clone where it is; `git pull` updates the
command. Without Homebrew, link it into any folder on your `PATH`. Then:

```sh
plato                 # list the skills and options
plato decide          # asks what to work on
plato launch "Dispatchers can now paste an address from an email. Shipped today."
plato synthesize "Rank the problems" -f interviews.txt
pbpaste | plato update "Exec update from these notes"
```

It sends only the rules, the principles, your profile and the skill you name: under 2,000 tokens
before your own profile and text. `--dry-run` shows the exact prompt. In a terminal you can keep
asking follow-ups; press Enter to quit.

Use another model with `-m`, or set `PLATO_MODEL`. To use a GGUF file you already have:

```sh
echo "FROM $HOME/Models/Llama-3.2-3B-Instruct-abliterated.Q4_K_M.gguf" > /tmp/Modelfile
ollama create llama3.2-abliterated -f /tmp/Modelfile
plato decide "Build or buy our help center search?" -m llama3.2-abliterated
```

What to expect:

- The model has no tools. It cannot open tickets, query data, use the store or load a second skill,
  so paste or attach what it needs. `triage`, `lifecycle` and `outcome` lose the most.
- The context is 8,192 tokens, with 2,048 kept for the reply. Text that does not fit is refused, not
  silently dropped. `--ctx` raises the limit and uses more memory.
- Small models invent facts, even when told not to. Check every name, number and link. In one small
  test of an exec update, `huihui_ai/qwen3.5-abliterated:4b` added a pull request and a teammate that
  did not exist; the default and a Llama 3.2 3B abliterated build stayed much closer to the notes.
  The default is not immune: given a one-line note, it made up a 12% rise in adoption.
- Use Claude for `napkin`. No model tested did the arithmetic reliably. The default doubted an impossible
  saving but got the sums wrong; the abliterated Qwen called it "worth it" in all four runs.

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
