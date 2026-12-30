#!/usr/bin/env python3
import json
import sys

cw = json.load(sys.stdin).get('context_window') or {}
pct = cw.get('used_percentage')
if pct is None:
    sys.exit(0)

if pct < 30:
    color = '\033[38;5;76m'
elif pct < 50:
    color = '\033[38;5;226m'
elif pct < 70:
    color = '\033[38;5;214m'
else:
    color = '\033[38;5;196m'

gray = '\033[38;5;245m'
reset = '\033[0m'

print(f"{color}{cw['total_input_tokens'] / 1000:.1f}K{reset} {gray}({pct:.0f}%){reset}", end='')
