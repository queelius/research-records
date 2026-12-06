"""Unit and integration tests for scripts/autosync.py."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import autosync  # noqa: E402


def _git(cwd: pathlib.Path, *args: str) -> str:
    res = subprocess.run(["git", *args], cwd=cwd, text=True, capture_output=True, check=True)
    return res.stdout.strip()


def _init_repo_with_bare_remote(tmp: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path]:
    remote = tmp / "remote.git"
    work = tmp / "work"
    _git(tmp, "init", "--bare", "-b", "main", str(remote))
    _git(tmp, "init", "-b", "main", str(work))
    _git(work, "config", "user.name", "Test User")
    _git(work, "config", "user.email", "test@example.com")
    _git(work, "remote", "add", "origin", str(remote))

    (work / "catalog.json").write_text(json.dumps({"schema_version": 1, "records": []}) + "\n", encoding="utf-8")
    _git(work, "add", "catalog.json")
    _git(work, "commit", "-m", "initial")
    _git(work, "push", "-u", "origin", "main")
    return work, remote


class TestAutosyncHelpers(unittest.TestCase):
    def test_parse_porcelain_paths_and_sensitive_detection(self) -> None:
        raw = " M README.md\0?? records/foo/record.json\0R  new.md\0old.md\0"
        paths = autosync.parse_porcelain_paths(raw)
        self.assertEqual(paths, ["README.md", "records/foo/record.json", "new.md"])

        self.assertEqual(autosync.find_sensitive_paths(["README.md", "records/foo/record.json"]), [])
        self.assertEqual(
            autosync.find_sensitive_paths(["foo/.env", "sub/credentials.json", "ok.json", "priv.pem"]),
            ["foo/.env", "sub/credentials.json", "priv.pem"],
        )

    def test_build_commit_message(self) -> None:
        msg1 = autosync.build_commit_message(["records/alpha/record.json", "records/alpha/README.md", "catalog.json"])
        self.assertEqual(msg1, "autosync: update 3 files [alpha]")

        msg2 = autosync.build_commit_message(["README.md"])
        self.assertEqual(msg2, "autosync: update 1 file (README.md)")

        many = [f"records/r{i}/record.json" for i in range(6)]
        msg3 = autosync.build_commit_message(many)
        self.assertIn("(+2 more)", msg3)


class TestAutosyncIntegration(unittest.TestCase):
    def test_auto_commit_and_push_to_bare_remote(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            work, remote = _init_repo_with_bare_remote(tmp)

            # Clean state -> no-op
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 0)
            self.assertIn("Clean and up to date", msg)

            # Add a valid new record and update catalog.json
            rec_dir = work / "records" / "demo-rec"
            rec_dir.mkdir(parents=True)
            (rec_dir / "record.json").write_text(json.dumps({"id": "demo-rec", "title": "Demo"}) + "\n", encoding="utf-8")
            (work / "catalog.json").write_text(
                json.dumps({"schema_version": 1, "records": [{"id": "demo-rec", "metadata": "records/demo-rec/record.json"}]}) + "\n",
                encoding="utf-8",
            )

            # Dry run leaves working tree untouched
            code_dry, msg_dry = autosync.sync_repo(work, branch="main", dry_run=True)
            self.assertEqual(code_dry, 0)
            self.assertIn("[dry-run]", msg_dry)
            self.assertNotEqual(_git(work, "status", "--porcelain"), "")

            # Real sync commits and pushes
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 0, msg)
            self.assertIn("demo-rec", msg)
            self.assertIn("pushed 1 commit(s)", msg)
            self.assertEqual(_git(work, "status", "--porcelain"), "")
            self.assertEqual(_git(work, "rev-parse", "HEAD"), _git(remote, "rev-parse", "refs/heads/main"))

    def test_skips_non_target_branch_and_invalid_json_and_sensitive_files(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            work, _ = _init_repo_with_bare_remote(tmp)

            # Non-target branch -> skip cleanly
            _git(work, "checkout", "-b", "feature/wip")
            (work / "notes.txt").write_text("wip\n", encoding="utf-8")
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 0)
            self.assertIn("Skipped: on branch 'feature/wip'", msg)

            # Back to main: nested sensitive file in untracked dir -> abort with code 2
            _git(work, "checkout", "main")
            nested = work / "untracked_dir"
            nested.mkdir()
            (nested / ".env").write_text("SECRET=1\n", encoding="utf-8")
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 2)
            self.assertIn("sensitive file(s)", msg)
            (nested / ".env").unlink()
            nested.rmdir()

            # Invalid catalog.json -> fail validation with code 1 and leave uncommitted
            (work / "catalog.json").write_text("{broken json", encoding="utf-8")
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 1)
            self.assertIn("validation failed", msg)

    def test_aborts_rebase_cleanly_on_conflict(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            work, remote = _init_repo_with_bare_remote(tmp)

            other = tmp / "other"
            _git(tmp, "clone", str(remote), str(other))
            _git(other, "config", "user.name", "Other")
            _git(other, "config", "user.email", "other@example.com")
            (other / "conflict.txt").write_text("remote line\n", encoding="utf-8")
            _git(other, "add", "conflict.txt")
            _git(other, "commit", "-m", "remote edit")
            _git(other, "push", "origin", "main")

            (work / "conflict.txt").write_text("local line\n", encoding="utf-8")
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 1)
            self.assertIn("Aborted rebase conflict", msg)
            # Rebase must be cleanly aborted (no in-progress git operation left behind)
            self.assertIsNone(autosync.in_progress_git_operation(work))

    def test_rebases_when_remote_is_ahead(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            work, remote = _init_repo_with_bare_remote(tmp)

            # Simulate another clone pushing a non-conflicting commit to remote
            other = tmp / "other"
            _git(tmp, "clone", str(remote), str(other))
            _git(other, "config", "user.name", "Other")
            _git(other, "config", "user.email", "other@example.com")
            (other / "from_other.txt").write_text("hello\n", encoding="utf-8")
            _git(other, "add", "from_other.txt")
            _git(other, "commit", "-m", "remote commit")
            _git(other, "push", "origin", "main")

            # Local change in work
            (work / "from_work.txt").write_text("local\n", encoding="utf-8")
            code, msg = autosync.sync_repo(work, branch="main")
            self.assertEqual(code, 0, msg)
            self.assertIn("pushed 1 commit(s)", msg)
            self.assertTrue((work / "from_other.txt").exists())
            self.assertTrue((work / "from_work.txt").exists())
            self.assertEqual(_git(work, "rev-parse", "HEAD"), _git(remote, "rev-parse", "refs/heads/main"))


if __name__ == "__main__":
    unittest.main()
