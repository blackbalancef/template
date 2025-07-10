#!/usr/bin/env python3
import json
import subprocess
from datetime import UTC, datetime
from pathlib import Path

VERSION_FILE = Path(__file__).parent.parent / 'version.json'

# Read version.json
with VERSION_FILE.open() as f:
    data = json.load(f)

# Bump patch version
version_parts = data['version'].split('.')
version_parts[-1] = str(int(version_parts[-1]) + 1)
data['version'] = '.'.join(version_parts)

# Update build date
now = datetime.now(UTC).strftime('%Y-%m-%d')
data['build'] = now

# Write back to version.json
with VERSION_FILE.open('w') as f:
    json.dump(data, f, indent=4)
    f.write('\n')

# Add version.json to commit (for pre-commit, just update file)
subprocess.run(['git', 'add', str(VERSION_FILE)], check=False)
