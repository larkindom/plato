#!/usr/bin/env python3
"""Check that every skill has frontmatter and that the marketplace lists every skill."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def frontmatter(path):
    lines = path.read_text().splitlines()
    if not lines or lines[0] != "---":
        return None
    fields = {}
    for line in lines[1:]:
        if line == "---":
            return fields
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return None


def private_leaks():
    """Refuse tracked files and commit authors that match the profile's private terms."""
    terms_file = Path.home() / ".plato/private-terms.txt"
    if not terms_file.exists():
        return []
    terms = [line.strip() for line in terms_file.read_text().splitlines()
             if line.strip() and not line.startswith("#")]
    pattern = re.compile("|".join(f"(?:{t})" for t in terms), re.IGNORECASE)
    leaks = []
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for name in tracked:
        try:
            text = (ROOT / name).read_text()
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if pattern.search(line):
                leaks.append(f"{name}:{number}: matches a private term")
    authors = subprocess.run(["git", "log", "--all", "--format=%an %ae %cn %ce"], cwd=ROOT,
                             capture_output=True, text=True).stdout
    if pattern.search(authors):
        leaks.append("git history: a commit author or committer matches a private term")
    return leaks


def main():
    errors = []
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    listed = {p for plugin in market["plugins"] for p in plugin.get("skills", [])}
    found = {"./" + str(p.parent.relative_to(ROOT)) for p in ROOT.glob("skills/*/SKILL.md")}

    for skill in sorted(found):
        fields = frontmatter(ROOT / skill / "SKILL.md")
        name = skill.rsplit("/", 1)[-1]
        if fields is None:
            errors.append(f"{skill}: no frontmatter")
        elif fields.get("name") != name:
            errors.append(f"{skill}: name is {fields.get('name')!r}, expected {name!r}")
        elif not fields.get("description"):
            errors.append(f"{skill}: no description")
    for skill in sorted(found - listed):
        errors.append(f"{skill}: not listed in marketplace.json")
    for skill in sorted(listed - found):
        errors.append(f"{skill}: listed in marketplace.json but has no SKILL.md")

    errors += private_leaks()

    for error in errors:
        print(error)
    print(f"{len(found)} skills, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
