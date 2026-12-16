#!/usr/bin/env python3
"""Exercise pr-fix and pr-preship handoffs with real Git and an offline gh fixture."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HELPER = Path(__file__).resolve().parents[1] / "pr-fix/scripts/handoff.py"
URL = "https://github.com/demo/app/pull/12"


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.repo = root / "work"
        self.repo.mkdir()
        self.env = dict(os.environ, PATH=str(root) + os.pathsep + os.environ["PATH"],
                        HOME=str(root), GIT_CONFIG_NOSYSTEM="1")
        gh = root / "gh"
        gh.write_text('#!/usr/bin/env python3\nimport os\nprint(os.environ["PR_JSON"])\n')
        gh.chmod(0o700)
        self.git("init", "-b", "integration")
        self.git("config", "user.name", "Tester")
        self.git("config", "user.email", "test@example.invalid")
        self.common = self.change("shared", "initial")
        self.git("switch", "-c", "topic")
        self.head = self.change("shared", "new")
        self.git("switch", "integration")
        self.base = self.change("another", "target")
        self.pr = dict(url=URL, state="OPEN", headRepository={"nameWithOwner": "fork/app"},
                       baseRefName="integration", baseRefOid=self.base,
                       headRefName="topic", headRefOid=self.head)

    def git(self, *args):
        return subprocess.check_output(["git", *args], text=True, cwd=self.repo,
                                       env=self.env, stderr=subprocess.PIPE).strip()

    def change(self, path, value):
        (self.repo / path).write_text(value)
        self.git("add", path)
        self.git("commit", "-m", value)
        return self.git("rev-parse", "HEAD")

    def run_helper(self, action, *args, fails=False):
        self.env["PR_JSON"] = json.dumps(self.pr)
        result = subprocess.run([sys.executable, HELPER, action, URL, *args],
                                cwd=self.repo, env=self.env, capture_output=True, text=True)
        if fails:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertNotIn("Traceback", result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def record(self):
        self.run_helper("start")
        self.run_helper("record", self.base, self.head, "--notes", "tests pass, two clean rounds")

    def prepare(self, candidate, *args, fails=False, folded=None):
        return self.run_helper("prepare", self.pr["baseRefOid"], self.head,
                               folded or self.head, candidate, "--notes", "tested",
                               *args, fails=fails)

    def status(self):
        return json.loads(self.run_helper("status"))["state"]

    def test_only_open_reviewed_pr(self):
        self.run_helper("status", fails=True)
        self.record()
        self.assertEqual(self.status(), "reviewed")
        for change in (dict(state="CLOSED"), dict(state="MERGED"), dict(headRepository=None),
                       dict(headRefName="other"), dict(baseRefName="main"),
                       dict(headRepository={"nameWithOwner": "other/app"}),
                       dict(url=URL + "0"), dict(headRefOid=self.common)):
            previous = self.pr.copy()
            self.pr.update(change)
            self.run_helper("status", fails=True)
            self.pr = previous
        self.run_helper("start")
        self.run_helper("status", fails=True)

    def test_record_requires_matching_start_and_pinned_tips(self):
        args = ("record", self.base, self.head, "--notes", "tests")
        self.run_helper(*args, fails=True)
        self.run_helper("start")
        self.pr["baseRefName"] = "main"
        self.run_helper(*args, fails=True)
        self.pr.update(baseRefName="integration", baseRefOid=self.common)
        self.run_helper(*args, fails=True)

    def test_already_tidy_and_based_needs_no_push(self):
        self.base = self.pr["baseRefOid"] = self.common
        self.record()
        data = json.loads(self.prepare(self.head))
        self.assertEqual(data["state"], "published")
        self.assertEqual(self.status(), "published")

    def test_empty_candidate_stops_even_with_review(self):
        self.record()
        self.prepare(self.base, "--review", "pair", fails=True)

    def test_fold_and_resume_across_worktrees(self):
        self.record()
        worktree = self.repo.parent / "candidate"
        self.git("worktree", "add", "--detach", str(worktree), self.base)
        self.repo = worktree
        candidate = self.change("shared", "new")
        self.prepare(candidate, folded=self.common, fails=True)
        self.prepare(self.head, fails=True)
        data = json.loads(self.prepare(candidate))
        self.assertEqual(data["state"], "prepared")
        self.assertEqual(data["pr"]["repo"], "fork/app")
        self.assertEqual(data["pr"]["ref"], "refs/heads/topic")
        self.assertEqual(data["head"], self.head)
        self.assertEqual(self.status(), "prepared")
        self.pr["headRefOid"] = candidate
        self.assertEqual(self.status(), "published")
        self.prepare(candidate, fails=True)
        self.pr["baseRefOid"] = self.common
        self.assertEqual(self.status(), "published-base-moved")

    def test_target_movement_and_local_repairs(self):
        self.record()
        self.pr["baseRefOid"] = self.change("extra", "incoming")
        candidate = self.change("shared", "new")
        self.prepare(candidate, fails=True)
        self.prepare(candidate, "--review", "pair")
        self.pr["baseRefOid"] = self.base
        self.assertEqual(self.status(), "prepared-base-moved")
        repaired = self.change("shared", "repair")
        self.prepare(repaired, fails=True)
        self.prepare(repaired, "--review", "full", "--fixed", candidate, fails=True)
        self.prepare(repaired, "--review", "full", "--fixed", repaired)
        self.assertEqual(self.status(), "prepared")

    def test_conflict_requires_review(self):
        self.base = self.pr["baseRefOid"] = self.change("shared", "conflict")
        self.record()
        resolved = self.change("shared", "resolved")
        self.prepare(resolved, fails=True)
        self.prepare(resolved, "--review", "pair")
        self.assertEqual(self.status(), "prepared")

    def test_missing_recovery_pin(self):
        self.record()
        pin = self.git("for-each-ref", "--format=%(refname)", "refs/pr-skills").splitlines()[0]
        self.git("update-ref", "-d", pin)
        self.run_helper("status", fails=True)

    def test_lease_rejects_concurrent_push_even_after_fetch(self):
        self.git("init", "--bare", "../remote.git")
        self.git("remote", "add", "origin", "../remote.git")
        self.git("push", "origin", "topic")
        self.record()
        candidate = self.change("shared", "new")
        data = json.loads(self.prepare(candidate))
        self.git("switch", "topic")
        other = self.change("another", "someone else")
        self.git("push", "origin", "topic")
        self.git("fetch", "origin")
        ref = data["pr"]["ref"]
        with self.assertRaises(subprocess.CalledProcessError):
            self.git("push", "--force-with-lease=" + ref + ":" + data["head"],
                     "origin", data["candidate"] + ":" + ref)
        self.assertEqual(self.git("ls-remote", "origin", ref).split()[0], other)
        self.pr["headRefOid"] = other
        self.run_helper("status", fails=True)


if __name__ == "__main__":
    unittest.main()
