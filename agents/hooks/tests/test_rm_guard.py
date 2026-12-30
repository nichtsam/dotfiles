import json
import subprocess
import sys
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "rm-guard.py"

BLOCKED = [
    "rm -rf build",
    "rm -fr build",
    "rm -Rf build",
    "rm -r -f build",
    "rm --recursive --force build",
    "cd web && rm -rf build",
    "true\nrm -rf build",
    "find . -name node_modules -exec rm -rf {} +",
    "ls | xargs rm -rf",
    "/bin/rm -rf build",
    "command rm -rf build",
    "bash <<'EOF'\nrm -rf build\nEOF",
]

ALLOWED = [
    "rm -r build",
    "rm -f build.log",
    "rm -r dist && tail -f server.log",
    "rm -r tmp; ls -lF",
    "rm -r tmp\nls -lF",
    "rm -f build.log && print -r done",
    "echo 'rm -rf build'",
    'git commit -m "explain why rm -rf was wrong"',
    "trash build",
    "cat <<'EOF'\nit's here\nEOF",
]


def run(command):
    event = {"tool_name": "Bash", "tool_input": {"command": command}}
    return subprocess.run([sys.executable, str(HOOK)], input=json.dumps(event), capture_output=True, text=True)


class RmGuardHook(unittest.TestCase):
    def test_blocks_recursive_force_removal(self):
        for command in BLOCKED:
            with self.subTest(command=command):
                self.assertEqual(run(command).returncode, 2)

    def test_allows_everything_else(self):
        for command in ALLOWED:
            with self.subTest(command=command):
                result = run(command)
                self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
