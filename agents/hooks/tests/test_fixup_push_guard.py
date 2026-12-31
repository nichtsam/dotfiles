import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "fixup-push-guard.py"


class FixupPushGuardHook(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "repo"
        self.remote = self.root / "remote.git"
        inherited = {k: v for k, v in os.environ.items() if not k.startswith("GIT_CONFIG_")}
        self.env = {
            **inherited,
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_COUNT": "2",
            "GIT_CONFIG_KEY_0": "hook.agent-fixup-guard.event",
            "GIT_CONFIG_VALUE_0": "pre-push",
            "GIT_CONFIG_KEY_1": "hook.agent-fixup-guard.command",
            "GIT_CONFIG_VALUE_1": f"{sys.executable} {HOOK}",
            "GIT_AUTHOR_NAME": "test",
            "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "test",
            "GIT_COMMITTER_EMAIL": "test@example.com",
        }
        self.run_git(self.root, "init", "--quiet", "--bare", str(self.remote))
        self.run_git(self.root, "init", "--quiet", "-b", "main", str(self.repo))
        self.git("remote", "add", "origin", str(self.remote))
        self.commit("initial")
        result = self.push("-u", "origin", "main")
        self.assertEqual(result.returncode, 0, result.stderr)

    def run_git(self, cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, env=self.env, capture_output=True, text=True)

    def git(self, *args):
        result = self.run_git(self.repo, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def commit(self, message):
        self.git("commit", "--quiet", "--allow-empty", "-m", message)

    def push(self, *args):
        return self.run_git(self.repo, "push", "--quiet", *args)

    def remote_subjects(self, branch="main"):
        result = self.run_git(self.remote, "log", "--format=%s", branch)
        return result.stdout.splitlines() if result.returncode == 0 else []

    def assert_blocked(self, *args, subject):
        before = {b: self.remote_subjects(b) for b in ["main", "feature"]}
        result = self.push(*args)
        self.assertNotEqual(result.returncode, 0, "push went through")
        self.assertIn("BLOCKED", result.stderr)
        self.assertIn(subject, result.stderr)
        self.assertEqual(before, {b: self.remote_subjects(b) for b in ["main", "feature"]})

    def assert_pushed(self, *args, branch="main"):
        result = self.push(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("rev-parse", branch), self.run_git(self.remote, "rev-parse", branch).stdout)

    def test_blocks_a_push_that_would_publish_a_fixup_commit(self):
        self.commit("add login")
        self.git("commit", "--quiet", "--allow-empty", "--fixup=HEAD")
        self.assert_blocked(subject="fixup! add login")

    def test_blocks_amend_and_squash_commits_too(self):
        for subject in ["amend! initial", "squash! initial"]:
            with self.subTest(subject=subject):
                branch = subject.split("!")[0]
                self.git("switch", "--quiet", "-c", branch, "origin/main")
                self.commit(subject)
                self.assert_blocked("origin", branch, subject=subject)

    def test_allows_a_push_without_fixup_commits(self):
        self.commit("add login")
        self.assert_pushed()

    def test_allows_a_push_when_the_only_fixup_is_already_on_the_remote(self):
        self.commit("fixup! initial")
        self.push("--no-verify")
        self.commit("add login")
        self.assert_pushed()

    def test_checks_the_branch_being_pushed_rather_than_the_checked_out_one(self):
        self.git("switch", "--quiet", "-c", "feature")
        self.commit("fixup! initial")
        self.git("switch", "--quiet", "main")
        self.commit("add login")
        self.assert_blocked("origin", "feature", subject="fixup! initial")
        self.assert_pushed("origin", "main")

    def test_allows_deleting_a_remote_branch(self):
        self.git("switch", "--quiet", "-c", "feature")
        self.push("origin", "feature")
        self.commit("fixup! initial")
        result = self.push("origin", "--delete", "feature")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.remote_subjects("feature"), [])


if __name__ == "__main__":
    unittest.main()
