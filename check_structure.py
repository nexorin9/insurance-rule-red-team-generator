#!/usr/bin/env python3
import os
from pathlib import Path

required_dirs = ['src', 'src/rules', 'src/graph', 'src/solver', 'src/generator', 'src/reporter', 'src/exporter', 'src/tools', 'tests', 'cli']
required_files = ['README.md', 'requirements.txt', 'buymeacoffee.png', '.gitignore']
base = Path('insurance-rule-red-team-generator')
errors = []
for d in required_dirs:
    if not (base / d).exists():
        errors.append(f'Missing directory: {d}')
for f in required_files:
    if not (base / f).exists():
        errors.append(f'Missing file: {f}')
if errors:
    for e in errors:
        print(f'ERROR: {e}')
    exit(1)
else:
    print('Structure OK')
    exit(0)