#!/usr/bin/env python3
"""Validate the repository's intentionally small Agent Skills format."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent.parent
errors = []
skills = sorted((root / 'skills').iterdir())
if not skills:
    errors.append('No skills found')
for skill in skills:
    if not skill.is_dir():
        errors.append(f'{skill}: expected a skill directory')
        continue
    path = skill / 'SKILL.md'
    if not path.is_file():
        errors.append(f'{path}: missing SKILL.md')
        continue
    text = path.read_text(encoding='utf-8')
    match = re.match(r'\A---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n', text)
    if not match:
        errors.append(f'{path}: expected name and description frontmatter')
    else:
        name, description = match.groups()
        if name != skill.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
            errors.append(f'{path}: invalid name or name does not match directory')
        if not description.strip() or len(description) > 1024:
            errors.append(f'{path}: description must be 1–1024 characters')
    if not re.search(r'^## Example request\s*$', text, re.M):
        errors.append(f'{path}: missing Example request section')
    if not re.search(r'^## (?:Output|Expected output)\s*$', text, re.M | re.I):
        errors.append(f'{path}: missing Output section')
for error in errors:
    print(error, file=sys.stderr)
print(f'Checked {len(skills)} skills; {len(errors)} errors')
sys.exit(bool(errors))
