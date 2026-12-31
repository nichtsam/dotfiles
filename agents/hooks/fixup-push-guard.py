#!/usr/bin/env python3
import subprocess
import sys

MARKERS = ("fixup!", "amend!", "squash!")

MESSAGE = """BLOCKED: this push would publish fixup commits:
{commits}
Do not retry with --no-verify. List them for the user and ask how to land each: squash now, \
squash after the user reads them, or keep them as their own commits. If the user asked to push \
them as they are, ask the user to run the push themselves."""


def unpublished_fixups(sha: str) -> list[str]:
    log = subprocess.run(
        ["git", "log", "--format=%h %s", sha, "--not", "--remotes"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return [line for line in log.splitlines() if line.split(" ", 1)[1].startswith(MARKERS)]


def main() -> int:
    found = []
    for line in sys.stdin:
        _, local_sha, _, _ = line.split()
        if set(local_sha) != {"0"}:
            found += unpublished_fixups(local_sha)
    if found:
        commits = "\n".join(f"  {commit}" for commit in dict.fromkeys(found))
        print(MESSAGE.format(commits=commits), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
