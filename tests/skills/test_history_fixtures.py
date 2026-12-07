"""Preparation of fixtures with a Git history, not agent-behavior assertions."""
import contextlib
import importlib.util
import io
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("history_fixtures", ROOT / "scripts/test-skills.py")
FIXTURES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FIXTURES)


def git(workspace, *args):
    return subprocess.run(["git", *args], cwd=workspace, check=True, capture_output=True, text=True).stdout


class HistoryFixtureTest(unittest.TestCase):
    def test_history_is_committed_with_tags_and_ends_at_files(self):
        for case in FIXTURES.cases():
            if not case.get("history"):
                continue
            with self.subTest(case=case["id"]), tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp) / "trial"
                with contextlib.redirect_stdout(io.StringIO()):
                    FIXTURES.prepare(case["id"], dest, "baseline")
                workspace = dest / "workspace"
                messages = git(workspace, "log", "--reverse", "--format=%s").splitlines()
                self.assertEqual(messages, [c["message"] for c in case["history"]])
                tags = {c["tag"] for c in case["history"] if c.get("tag")}
                self.assertEqual(set(git(workspace, "tag").split()), tags)
                self.assertEqual(git(workspace, "status", "--porcelain"), "")


if __name__ == "__main__":
    unittest.main()
