#!/usr/bin/env python3
"""Make the agent justify edits to tests that existed before the current turn.

Claude Code runs this as two hooks:
  UserPromptSubmit: `test-guard.py snapshot` records the repo state when a turn starts.
  Stop: `test-guard.py check` blocks once if the turn changed or removed lines in test
  files that existed at that snapshot, and asks for the evidence that the test was wrong.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

STATE_DIR = Path(os.environ.get("TEST_GUARD_STATE_DIR", Path.home() / ".claude" / "test-guard"))

TEST_PATH = re.compile(
    r"(^|/)(tests?|__tests__|spec)/"
    r"|(^|/)test_[^/]+\.py$"
    r"|_test\.(py|go)$"
    r"|\.(test|spec)\.[cm]?[jt]sx?$"
)

MESSAGE = """These test files existed before this turn, so they were already approved:
{files}
This turn changed or removed lines in them. Overturning an approved test needs evidence.
In your final reply, for each file, say what you changed and give the evidence chain that
the test was wrong rather than the code, each piece with its source (file:line, commit,
spec or requirement). If the test was right, revert your change and fix the code instead."""


def git(cwd: str, *args: str) -> str | None:
    # A turn can delete or move the repo, or the session's working directory.
    if not os.path.isdir(cwd):
        return None
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def snapshot(event: dict) -> int:
    state = STATE_DIR / event["session_id"]
    repo = git(event["cwd"], "rev-parse", "--show-toplevel")
    head = repo and git(repo, "rev-parse", "--verify", "--quiet", "HEAD")
    if not head:
        state.unlink(missing_ok=True)
        return 0
    ref = git(repo, "stash", "create") or head
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    state.write_text(json.dumps({"repo": repo, "ref": ref}))
    return 0


def check(event: dict) -> int:
    if event.get("stop_hook_active"):
        return 0
    try:
        state = json.loads((STATE_DIR / event["session_id"]).read_text())
    except (FileNotFoundError, ValueError):
        return 0
    diff = git(state["repo"], "diff", "--no-renames", "--numstat", "--diff-filter=MD", state["ref"])
    if not diff:
        return 0
    flagged = []
    for line in diff.splitlines():
        _added, removed, path = line.split("\t", 2)
        if removed != "0" and TEST_PATH.search(path):
            flagged.append(path)
    if not flagged:
        return 0
    print(MESSAGE.format(files="\n".join(f"- {path}" for path in flagged)), file=sys.stderr)
    return 2


def main() -> int:
    event = json.load(sys.stdin)
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "snapshot":
        return snapshot(event)
    if mode == "check":
        return check(event)
    return 0


if __name__ == "__main__":
    sys.exit(main())
