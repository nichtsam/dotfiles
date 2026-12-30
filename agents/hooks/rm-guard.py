#!/usr/bin/env python3
import json
import shlex
import sys

SEPARATORS = ";&|()\n"


def words(command: str, quoting: bool = True) -> list[str]:
    lexer = shlex.shlex(command, posix=True, punctuation_chars=SEPARATORS)
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    if not quoting:
        lexer.quotes = lexer.escape = ""
    return list(lexer)


def removes_recursively_by_force(command: str) -> bool:
    try:
        tokens = words(command)
    except ValueError:
        tokens = words(command, quoting=False)
    for i, token in enumerate(tokens):
        if token.rsplit("/", 1)[-1] != "rm":
            continue
        flags = set()
        for arg in tokens[i + 1 :]:
            if set(arg) <= set(SEPARATORS):
                break
            if arg == "--recursive":
                flags.add("r")
            elif arg == "--force":
                flags.add("f")
            elif arg.startswith("-") and not arg.startswith("--"):
                flags.update(arg[1:].lower())
        if {"r", "f"} <= flags:
            return True
    return False


def main() -> int:
    command = json.load(sys.stdin)["tool_input"]["command"]
    if removes_recursively_by_force(command):
        print("BLOCKED: Use trash instead of rm -rf", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
