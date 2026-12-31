#!/usr/bin/env python3
from __future__ import annotations

import contextlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

STATE_DIR = Path(os.environ.get("TEST_GUARD_STATE_DIR", Path.home() / ".claude" / "test-guard"))
STALE_AFTER_SECONDS = 7 * 24 * 3600

TEST_PATH = re.compile(
    r"(^|/)(tests?|__tests__|spec)/"
    r"|(^|/)test_[^/]+\.py$"
    r"|_test\.(py|go)$"
    r"|\.(test|spec)\.[cm]?[jt]sx?$"
)

SKIP_MARK = (
    r"[.@](skip(if|If|Unless|Test)?|Skip(Now|f)?|xfail|expectedFailure|importorskip)\b"
    r"|(?<![\w.])x(it|describe|test)\("
    r"|#\[ignore\b"
)
FOCUS_MARK = r"\b(it|test|describe)\.only\b|(?<![\w.])f(it|describe)\("
BARE_RETURN = r"(^|[:){])\s*return;?\s*}?\s*$"
TURNS_TESTS_OFF = re.compile("|".join([SKIP_MARK, FOCUS_MARK, BARE_RETURN]))

MESSAGE = """These test files existed before this turn, so they were already approved:
{files}
This turn changed or removed lines in them, or added a skip, a focus or a bare return.
Overturning an approved test needs evidence.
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
    cutoff = time.time() - STALE_AFTER_SECONDS
    for old in STATE_DIR.glob("*"):
        with contextlib.suppress(FileNotFoundError):
            if old.stat().st_mtime < cutoff:
                old.unlink()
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
    state_file = STATE_DIR / event["session_id"]
    try:
        state = json.loads(state_file.read_text())
    except (FileNotFoundError, ValueError):
        return 0
    diff = git(state["repo"], "diff", "--no-renames", "--numstat", "--diff-filter=MD", state["ref"])
    if not diff:
        return 0
    flagged, added_only = [], []
    for line in diff.splitlines():
        _added, removed, path = line.split("\t", 2)
        if TEST_PATH.search(path):
            (flagged if removed != "0" else added_only).append(path)
    if added_only:
        patch = git(state["repo"], "diff", "-U0", state["ref"], "--", *added_only) or ""
        for line in patch.splitlines():
            if line.startswith("+++ b/"):
                path = line[len("+++ b/"):]
            elif line.startswith("+") and TURNS_TESTS_OFF.search(line[1:]) and path not in flagged:
                flagged.append(path)
    if "reported" in state:
        changed = (git(state["repo"], "diff", "--no-renames", "--name-only", state["reported"]) or "").splitlines()
        flagged = [path for path in flagged if path in changed]
    if not flagged:
        return 0
    state["reported"] = git(state["repo"], "stash", "create") or git(state["repo"], "rev-parse", "HEAD")
    state_file.write_text(json.dumps(state))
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
