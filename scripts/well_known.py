#!/usr/bin/env python3
"""Write the files muz.li serves at /.well-known/agent-skills/.

Agent Skills Discovery, v0.2.0 (github.com/cloudflare/agent-skills-discovery-rfc):
an index.json that lists each skill with the SHA-256 of the file it points to.
The digest is of the exact bytes served, so run this again after every change
to a SKILL.md and ship both files together.

Usage:
    python3 scripts/well_known.py <site public folder>

For muz.li that folder is muzli-website-nuxt/public. It writes
    <folder>/.well-known/agent-skills/index.json
    <folder>/.well-known/agent-skills/<skill>/SKILL.md
"""
import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = 'https://schemas.agentskills.io/discovery/0.2.0/schema.json'
ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r'^(?!.*--)[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$')


def frontmatter(text: str) -> dict:
    """The top-level `key: value` lines of a SKILL.md's frontmatter."""
    parts = text.split('---\n', 2)
    if len(parts) < 3 or parts[0].strip():
        raise SystemExit('SKILL.md has no frontmatter')
    fields = {}
    for line in parts[1].splitlines():
        match = re.match(r'^([a-z-]+):\s*(.*)$', line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip('"')
    return fields


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1]) / '.well-known' / 'agent-skills'
    skills = []
    for skill_file in sorted(ROOT.glob('skills/*/SKILL.md')):
        raw = skill_file.read_bytes()
        fields = frontmatter(raw.decode('utf-8'))
        name, description = fields.get('name', ''), fields.get('description', '')
        if name != skill_file.parent.name or not NAME.match(name):
            raise SystemExit(f'{skill_file}: name must match its folder and the Agent Skills naming rules')
        if not 1 <= len(description) <= 1024:
            raise SystemExit(f'{skill_file}: description must be 1 to 1024 characters, it is {len(description)}')
        target = out / name / 'SKILL.md'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
        skills.append({
            'name': name,
            'type': 'skill-md',
            'description': description,
            'url': f'/.well-known/agent-skills/{name}/SKILL.md',
            'digest': 'sha256:' + hashlib.sha256(raw).hexdigest(),
        })
    if not skills:
        raise SystemExit('no skills found under skills/')
    index = out / 'index.json'
    index.write_text(json.dumps({'$schema': SCHEMA, 'skills': skills}, indent=2) + '\n', encoding='utf-8')
    for skill in skills:
        print(f"{skill['name']}  {skill['digest']}")
    print(f'wrote {index}')


if __name__ == '__main__':
    main()
