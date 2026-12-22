#!/usr/bin/env python3
"""Run one Plato skill on a local model through Ollama, without Claude Code.

Sends only the principles, your profile and the one skill you name, so the prompt fits a small
context window. The model gets no tools: it sees what you type, pipe in or attach, and nothing else.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "qwen3.5:4b"
CHARS_PER_TOKEN = 3  # deliberately low, so the estimate errs towards refusing
VOICE_SKILLS = {"update", "launch"}

RULES = """You are Plato, a product management assistant running on a local model.
Follow the skill below for the person's request. These rules override the skill:
- You have no tools, no store and no web. You cannot open links, read files, query data or load
  other skills. Work only from the text in this conversation, and skip any step that needs more.
- Never claim to have looked something up, saved, sent or assigned anything.
- Never invent a number, name, date, quote or source. Mark estimates as *guess* and unknowns as TBD.
- If a missing fact would change the answer, say which one.
- Be brief. Give the finished output, not a description of the steps."""


def body(path):
    """A skill's text without its frontmatter or the line that loads the plato skill."""
    text = re.sub(r"\A---\n.*?\n---\n", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
    return re.sub(r"Load the `plato` skill first if this session has not\.\s*", "", text).strip()


def principles():
    """Only the principles section of the plato skill; the rest is about Claude Code and the store."""
    match = re.search(r"^## 2\. Principles\n(.*?)(?=^## )", body(ROOT / "skills/plato/SKILL.md"),
                      re.DOTALL | re.MULTILINE)
    if not match:
        sys.exit("skills/plato/SKILL.md has no '## 2. Principles' section")
    return match.group(1).strip()


def system_prompt(skill, profile):
    def mine(name):
        path = profile / name
        return path.read_text(encoding="utf-8").strip() if path.is_file() else ""

    parts = [("Rules", RULES), ("Principles", principles()),
             ("The person's principles (these win on conflict)", mine("principles.md")),
             ("The person's context", mine("context.md"))]
    if skill in VOICE_SKILLS:
        parts.append(("The person's voice", mine("voice.md")))
    parts.append(("Skill", body(ROOT / f"skills/{skill}/SKILL.md")))
    if skill == "spec":
        template = mine("spec-template.md") or (ROOT / "skills/spec/template.md").read_text(encoding="utf-8")
        parts.append(("Spec template", template.strip()))
    return "\n\n".join(f"<<< {title} >>>\n{text}" for title, text in parts if text)


def ollama_url(host):
    """OLLAMA_HOST may leave out the scheme and the port."""
    if "://" in host:
        return host.rstrip("/")
    return "http://" + (host if re.search(r":\d+$", host) else host + ":11434")


def estimate(messages):
    return sum(len(m["content"]) for m in messages) // CHARS_PER_TOKEN


def chat(args, messages):
    """Stream one reply to stdout; return its text and the context tokens used so far."""
    payload = {"model": args.model, "messages": messages, "stream": True, "think": args.think,
               "options": {"num_ctx": args.ctx, "num_predict": args.max_output}}
    request = urllib.request.Request(args.host + "/api/chat", json.dumps(payload).encode(),
                                     {"Content-Type": "application/json"})
    reply, last = [], {}
    try:
        with urllib.request.urlopen(request, timeout=600) as response:
            for line in response:
                last = json.loads(line)
                if "error" in last:
                    sys.exit(f"\nOllama: {last['error']}")
                text = last.get("message", {}).get("content", "")
                reply.append(text)
                print(text, end="", flush=True)
    except urllib.error.HTTPError as error:
        detail = error.read().decode(errors="replace")
        hint = f"\nInstall it with: ollama pull {args.model}" if error.code == 404 else ""
        sys.exit(f"Ollama: {detail}{hint}")
    except OSError as error:
        sys.exit(f"Cannot reach Ollama at {args.host} ({error}). Is the app open?")
    print()
    if not last.get("done"):
        sys.exit("The reply was cut off: Ollama closed the connection early.")
    if last.get("done_reason") == "length":
        print("[cut off at the output limit; raise --max-output]", file=sys.stderr)
    if not "".join(reply).strip():
        print("[the model returned no visible reply; try again]", file=sys.stderr)
    used, wrote = last.get("prompt_eval_count", 0), last.get("eval_count", 0)
    speed = wrote / (last.get("eval_duration", 0) / 1e9 or 1)
    print(f"[{used} tokens in, {wrote} out, {speed:.0f}/s, context {args.ctx}]", file=sys.stderr)
    print("[check every name, number and link: small models invent them]", file=sys.stderr)
    return "".join(reply), used + wrote


def main():
    skills = sorted(p.parent.name for p in ROOT.glob("skills/*/SKILL.md") if p.parent.name != "plato")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("skill", choices=skills)
    parser.add_argument("request", nargs="*", help="what you want; piped text is added to it")
    parser.add_argument("-f", "--file", action="append", default=[], type=Path, help="attach a text file (repeatable)")
    parser.add_argument("-m", "--model", default=os.environ.get("PLATO_MODEL") or DEFAULT_MODEL)
    parser.add_argument("--ctx", type=int, default=8192, help="context window in tokens (default 8192)")
    parser.add_argument("--max-output", type=int, default=2048, help="longest reply in tokens (default 2048)")
    parser.add_argument("--think", action="store_true", help="let the model reason first (slower)")
    parser.add_argument("--dry-run", action="store_true", help="print the prompt and its size, then stop")
    if len(sys.argv) == 1:
        parser.print_help()
        return
    args = parser.parse_args()
    args.host = ollama_url(os.environ.get("OLLAMA_HOST") or "127.0.0.1")

    request = [" ".join(args.request)]
    if not sys.stdin.isatty():
        request.append(sys.stdin.read())
    for path in args.file:
        try:
            request.append(f"<<< {path.name} >>>\n{path.read_text(encoding='utf-8')}")
        except (OSError, UnicodeDecodeError) as error:
            parser.error(f"cannot read {path} as text: {error}")
    request = "\n\n".join(part.strip() for part in request if part.strip())
    if not request and sys.stdin.isatty():
        try:
            request = input(f"What should {args.skill} work on? ").strip()
        except EOFError:
            print()
    if not request:
        parser.error("say what you want, pipe text in, or attach a file with -f")

    messages = [{"role": "system", "content": system_prompt(args.skill, Path.home() / ".plato")},
                {"role": "user", "content": request}]
    if args.dry_run:
        print("\n\n".join(m["content"] for m in messages))
        print(f"[about {estimate(messages)} tokens, high estimate]", file=sys.stderr)
        return

    # Ollama silently drops the oldest text when a prompt overflows, so refuse instead.
    needed = estimate(messages) + args.max_output
    if needed > args.ctx:
        sys.exit(f"Too long: about {needed} tokens with room for the reply, but the context is {args.ctx}.\n"
                 "Attach less, or raise --ctx if you have the memory.")
    while True:
        reply, used = chat(args, messages)
        if not (sys.stdin.isatty() and sys.stdout.isatty()):
            return
        try:
            follow_up = input("\nFollow up (Enter to quit): ").strip()
        except (EOFError, KeyboardInterrupt):
            return
        if not follow_up:
            return
        if used + len(follow_up) // CHARS_PER_TOKEN + args.max_output > args.ctx:
            sys.exit("The conversation has filled the context. Start again, or raise --ctx.")
        messages += [{"role": "assistant", "content": reply}, {"role": "user", "content": follow_up}]


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
