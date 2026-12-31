import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "test-guard.py"

TEST_FILE = "tests/test_app.py"
SPEC_FILE = "web/app.test.ts"
SOURCE_FILE = "app.py"
RUST_TEST_FILE = "tests/math.rs"

INITIAL = {
    TEST_FILE: "def test_add():\n    assert add(1, 2) == 3\n",
    SPEC_FILE: "it('adds', () => {\n  expect(add(1, 2)).toBe(3)\n})\n",
    SOURCE_FILE: "def add(a, b):\n    return a + b\n",
    RUST_TEST_FILE: "#[test]\nfn adds() {\n    assert_eq!(add(1, 2), 3);\n}\n",
}

WEAKENED_TEST = "def test_add():\n    pass\n"


class TestGuardHook(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.env = {
            **os.environ,
            "TEST_GUARD_STATE_DIR": str(self.root / "state"),
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
        }
        self.git("init", "--quiet")
        for path, text in INITIAL.items():
            self.write(path, text)
        self.git("add", ".")
        self.git("commit", "--quiet", "-m", "initial")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, env=self.env, check=True, capture_output=True)

    def write(self, path, text):
        file = self.repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)

    def hook(self, mode, cwd=None, **event):
        return subprocess.run(
            [sys.executable, str(HOOK), mode],
            input=json.dumps({"session_id": "session", "cwd": str(cwd or self.repo), **event}),
            env=self.env,
            capture_output=True,
            text=True,
        )

    def turn(self, change, **stop_event):
        self.hook("snapshot")
        change()
        return self.hook("check", **stop_event)

    def assertBlocks(self, result, path):
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(path, result.stderr)

    def assertAllows(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_blocks_a_removed_line_in_an_existing_test(self):
        result = self.turn(lambda: self.write(TEST_FILE, WEAKENED_TEST))
        self.assertBlocks(result, TEST_FILE)

    def test_blocks_deleting_an_existing_test(self):
        result = self.turn(lambda: (self.repo / TEST_FILE).unlink())
        self.assertBlocks(result, TEST_FILE)

    def test_blocks_an_added_skip(self):
        result = self.turn(lambda: self.write(TEST_FILE, "import pytest\n\n@pytest.mark.skip\n" + INITIAL[TEST_FILE]))
        self.assertBlocks(result, TEST_FILE)

    def test_blocks_an_added_focus(self):
        result = self.turn(lambda: self.write(SPEC_FILE, INITIAL[SPEC_FILE] + "it.only('subtracts', () => {})\n"))
        self.assertBlocks(result, SPEC_FILE)

    def test_blocks_an_added_bare_return(self):
        result = self.turn(lambda: self.write(TEST_FILE, INITIAL[TEST_FILE].replace("():\n", "():\n    return\n")))
        self.assertBlocks(result, TEST_FILE)

    def test_blocks_an_added_x_prefixed_skip(self):
        changes = {
            "xdescribe": "xdescribe('math', () => {\n" + INITIAL[SPEC_FILE] + "})\n",
            "xit": INITIAL[SPEC_FILE] + "xit('subtracts', () => {})\n",
            "xtest": INITIAL[SPEC_FILE] + "xtest('subtracts', () => {})\n",
        }
        for name, text in changes.items():
            with self.subTest(name):
                self.write(SPEC_FILE, INITIAL[SPEC_FILE])
                self.assertBlocks(self.turn(lambda: self.write(SPEC_FILE, text)), SPEC_FILE)

    def test_blocks_an_added_rust_ignore(self):
        result = self.turn(lambda: self.write(RUST_TEST_FILE, "#[ignore]\n" + INITIAL[RUST_TEST_FILE]))
        self.assertBlocks(result, RUST_TEST_FILE)

    def test_allows_an_added_test_that_calls_exit(self):
        added = INITIAL[SPEC_FILE] + "it('exits', () => {\n  expect(() => process.exit(1)).toThrow()\n})\n"
        self.assertAllows(self.turn(lambda: self.write(SPEC_FILE, added)))

    def test_allows_an_added_test(self):
        added = INITIAL[TEST_FILE] + "\n\ndef test_add_negative():\n    assert add(-1, -2) == -3\n"
        self.assertAllows(self.turn(lambda: self.write(TEST_FILE, added)))

    def test_allows_a_new_test_file(self):
        self.assertAllows(self.turn(lambda: self.write("tests/test_new.py", WEAKENED_TEST)))

    def test_allows_a_source_change(self):
        self.assertAllows(self.turn(lambda: self.write(SOURCE_FILE, "def add(a, b):\n    return b + a\n")))

    def test_allows_test_changes_from_an_earlier_turn(self):
        self.write(TEST_FILE, WEAKENED_TEST)
        self.assertAllows(self.turn(lambda: None))

    def test_allows_a_second_stop_after_reporting_the_same_change(self):
        self.assertBlocks(self.turn(lambda: self.write(TEST_FILE, WEAKENED_TEST)), TEST_FILE)
        self.assertAllows(self.hook("check", stop_hook_active=True))

    def test_allows_reverting_a_reported_change(self):
        self.assertBlocks(self.turn(lambda: self.write(TEST_FILE, WEAKENED_TEST)), TEST_FILE)
        self.write(TEST_FILE, INITIAL[TEST_FILE])
        self.assertAllows(self.hook("check", stop_hook_active=True))

    def test_blocks_a_further_change_to_a_reported_test(self):
        self.assertBlocks(self.turn(lambda: self.write(TEST_FILE, WEAKENED_TEST)), TEST_FILE)
        self.write(TEST_FILE, "def test_add():\n    assert True\n")
        self.assertBlocks(self.hook("check", stop_hook_active=True), TEST_FILE)

    def test_blocks_a_test_change_made_after_another_hook_stopped_the_turn(self):
        self.hook("snapshot")
        self.assertAllows(self.hook("check"))
        self.write(TEST_FILE, WEAKENED_TEST)
        self.assertBlocks(self.hook("check", stop_hook_active=True), TEST_FILE)

    def test_removes_state_left_over_from_old_sessions(self):
        state_dir = self.root / "state"
        state_dir.mkdir()
        old, recent = state_dir / "old-session", state_dir / "recent-session"
        for path in (old, recent):
            path.write_text("{}")
        eight_days_ago = time.time() - 8 * 24 * 3600
        os.utime(old, (eight_days_ago, eight_days_ago))
        self.hook("snapshot")
        self.assertFalse(old.exists())
        self.assertTrue(recent.exists())

    def test_allows_a_turn_that_started_outside_a_repo(self):
        self.hook("snapshot")
        plain = self.root / "plain"
        plain.mkdir()
        self.hook("snapshot", cwd=plain)
        self.write(TEST_FILE, WEAKENED_TEST)
        self.assertAllows(self.hook("check", cwd=plain))


if __name__ == "__main__":
    unittest.main()
