#!/usr/bin/env python3
"""Check that every skill has frontmatter and that the marketplace lists every skill."""
import json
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

    for error in errors:
        print(error)
    print(f"{len(found)} skills, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
