#!/usr/bin/env python3
"""Safely auto-commit and push changes in research-records on a schedule.

Designed to run under a systemd user timer (`research-records-sync.timer`).
Guards against:
- concurrent runs (advisory flock)
- non-target branches, detached HEAD, or in-progress merge/rebase
- accidental sensitive/credential files
- half-edited or invalid JSON/records (runs unit tests before committing)
- remote divergence (rebases cleanly, aborts rebase on conflict)
"""

from __future__ import annotations

import argparse
import fcntl
import json
import pathlib
import re
import subprocess
import sys
import tempfile
from typing import Sequence

SENSITIVE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"(^|/)\.env($|\.)"),
    re.compile(r"(^|/)\.zenodo\.toml$"),
    re.compile(r"(^|/)credentials\.json$", re.I),
    re.compile(r"\.(pem|key|p12|pfx)$", re.I),
    re.compile(r"(^|/)id_(rsa|ed25519|ecdsa)$"),
)


def run_git(repo_root: pathlib.Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=repo_root,
        text=True,
        capture_output=True,
        check=check,
    )


def in_progress_git_operation(repo_root: pathlib.Path) -> str | None:
    """Detect an active merge, rebase, cherry-pick, or revert."""
    git_dir_res = run_git(repo_root, "rev-parse", "--git-dir", check=False)
    if git_dir_res.returncode != 0:
        return "not-a-git-repo"
    git_dir = pathlib.Path(git_dir_res.stdout.strip())
    if not git_dir.is_absolute():
        git_dir = (repo_root / git_dir).resolve()
    for marker, label in (
        ("MERGE_HEAD", "merge"),
        ("rebase-merge", "rebase"),
        ("rebase-apply", "rebase"),
        ("CHERRY_PICK_HEAD", "cherry-pick"),
        ("REVERT_HEAD", "revert"),
    ):
        if (git_dir / marker).exists():
            return label
    return None


def parse_porcelain_paths(porcelain_output: str) -> list[str]:
    """Extract file paths from `git status --porcelain -z` output."""
    paths: list[str] = []
    entries = porcelain_output.split("\0")
    i = 0
    while i < len(entries):
        entry = entries[i]
        if not entry:
            i += 1
            continue
        status = entry[:2]
        path = entry[3:]
        paths.append(path)
        # Renames/copies emit an extra NUL-terminated original path
        if status[0] in ("R", "C") or status[1] in ("R", "C"):
            i += 2
        else:
            i += 1
    return paths


def find_sensitive_paths(paths: Sequence[str]) -> list[str]:
    flagged: list[str] = []
    for p in paths:
        norm = p.replace("\\", "/")
        if any(pat.search(norm) for pat in SENSITIVE_PATTERNS):
            flagged.append(p)
    return flagged


def build_commit_message(paths: Sequence[str]) -> str:
    """Build a concise, informative commit message summarizing changed records/files."""
    record_ids: list[str] = []
    other_files: list[str] = []
    for p in paths:
        parts = pathlib.PurePosixPath(p.replace("\\", "/")).parts
        if len(parts) >= 2 and parts[0] == "records":
            rid = parts[1]
            if rid not in record_ids:
                record_ids.append(rid)
        else:
            other_files.append(p)

    count = len(paths)
    noun = "file" if count == 1 else "files"
    if record_ids:
        shown = ", ".join(record_ids[:4])
        suffix = f" (+{len(record_ids) - 4} more)" if len(record_ids) > 4 else ""
        return f"autosync: update {count} {noun} [{shown}{suffix}]"
    shown = ", ".join(other_files[:3])
    suffix = f" (+{len(other_files) - 3} more)" if len(other_files) > 3 else ""
    return f"autosync: update {count} {noun} ({shown}{suffix})"


def validate_repo(repo_root: pathlib.Path) -> tuple[bool, str]:
    """Validate catalog/records JSON, run tests if present, and test-build site if builder exists."""
    cat_path = repo_root / "catalog.json"
    if cat_path.exists():
        try:
            cat = json.loads(cat_path.read_text(encoding="utf-8"))
        except Exception as exc:
            return False, f"Invalid catalog.json: {exc}"
        for entry in cat.get("records", []):
            mpath = repo_root / entry["metadata"]
            if not mpath.exists():
                return False, f"Missing metadata file: {entry['metadata']}"
            try:
                rec = json.loads(mpath.read_text(encoding="utf-8"))
            except Exception as exc:
                return False, f"Invalid JSON in {entry['metadata']}: {exc}"
            if str(rec.get("id")) != str(entry.get("id")):
                return False, f"ID mismatch in {entry['metadata']}: {rec.get('id')} != {entry.get('id')}"

    tests_dir = repo_root / "tests"
    if tests_dir.is_dir():
        res = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
            cwd=repo_root,
            text=True,
            capture_output=True,
            check=False,
        )
        if res.returncode != 0:
            detail = (res.stderr or res.stdout).strip().splitlines()[-1:]
            return False, f"Test suite failed: {' '.join(detail)}"

    builder = repo_root / "scripts" / "build_site.py"
    if builder.is_file() and cat_path.exists():
        with tempfile.TemporaryDirectory() as tmp:
            res = subprocess.run(
                [sys.executable, str(builder), "--repo-root", str(repo_root), "--output", tmp],
                cwd=repo_root,
                text=True,
                capture_output=True,
                check=False,
            )
            if res.returncode != 0:
                detail = (res.stderr or res.stdout).strip().splitlines()[-1:]
                return False, f"Site build failed: {' '.join(detail)}"

    return True, "ok"


def sync_repo(
    repo_root: pathlib.Path,
    *,
    branch: str = "main",
    remote: str = "origin",
    dry_run: bool = False,
    skip_validate: bool = False,
    skip_push: bool = False,
) -> tuple[int, str]:
    """Run one safe auto-commit and push cycle. Returns (exit_code, message)."""
    op = in_progress_git_operation(repo_root)
    if op is not None:
        return 0, f"Skipped: git operation in progress ({op})."

    cur_branch = run_git(repo_root, "symbolic-ref", "--short", "HEAD", check=False)
    if cur_branch.returncode != 0:
        return 0, "Skipped: detached HEAD."
    active_branch = cur_branch.stdout.strip()
    if active_branch != branch:
        return 0, f"Skipped: on branch '{active_branch}', configured for '{branch}'."

    status_res = run_git(repo_root, "status", "--porcelain", "-z", "-uall")
    changed_paths = parse_porcelain_paths(status_res.stdout)

    sensitive = find_sensitive_paths(changed_paths)
    if sensitive:
        return 2, f"Aborted: sensitive file(s) detected in working tree: {', '.join(sensitive)}"

    committed_msg = None
    if changed_paths:
        if not skip_validate:
            ok, reason = validate_repo(repo_root)
            if not ok:
                return 1, f"Skipped commit: validation failed ({reason})."

        commit_msg = build_commit_message(changed_paths)
        if dry_run:
            committed_msg = f"[dry-run] Would commit: {commit_msg}"
        else:
            run_git(repo_root, "add", "-A")
            # Re-check staged diff (e.g. if only ignored or empty changes remained)
            staged = run_git(repo_root, "diff", "--cached", "--quiet", check=False)
            if staged.returncode != 0:
                run_git(repo_root, "commit", "-m", commit_msg)
                committed_msg = f"Committed: {commit_msg}"

    if skip_push:
        return 0, committed_msg or "Clean working tree; nothing to commit."

    # Check if remote exists
    rem = run_git(repo_root, "remote", "get-url", remote, check=False)
    if rem.returncode != 0:
        return 0, (committed_msg or "Clean") + f" (no remote '{remote}' configured)."

    if dry_run:
        ahead_res = run_git(repo_root, "rev-list", "--count", f"{remote}/{branch}..HEAD", check=False)
        ahead = int(ahead_res.stdout.strip()) if ahead_res.returncode == 0 and ahead_res.stdout.strip().isdigit() else 0
        if committed_msg:
            return 0, f"{committed_msg}; would push to {remote}/{branch}."
        if ahead > 0:
            return 0, f"[dry-run] Would push {ahead} unpushed commit(s) to {remote}/{branch}."
        return 0, f"[dry-run] Clean and up to date with {remote}/{branch}."

    # Fetch remote and rebase if needed
    fetch = run_git(repo_root, "fetch", remote, branch, check=False)
    if fetch.returncode != 0:
        return 1, f"Fetch failed from {remote}/{branch}: {fetch.stderr.strip()}"

    counts = run_git(repo_root, "rev-list", "--left-right", "--count", f"{remote}/{branch}...HEAD", check=False)
    behind, ahead = 0, 0
    if counts.returncode == 0:
        parts = counts.stdout.strip().split()
        if len(parts) == 2:
            behind, ahead = int(parts[0]), int(parts[1])

    if behind > 0:
        rebase = run_git(repo_root, "rebase", f"{remote}/{branch}", check=False)
        if rebase.returncode != 0:
            run_git(repo_root, "rebase", "--abort", check=False)
            return 1, f"Aborted rebase conflict against {remote}/{branch}: {rebase.stderr.strip()}"
        # Recompute ahead after rebase
        counts2 = run_git(repo_root, "rev-list", "--count", f"{remote}/{branch}..HEAD", check=False)
        ahead = int(counts2.stdout.strip()) if counts2.returncode == 0 and counts2.stdout.strip().isdigit() else 0

    if ahead > 0:
        push = run_git(repo_root, "push", remote, branch, check=False)
        if push.returncode != 0:
            return 1, f"Push failed to {remote}/{branch}: {push.stderr.strip()}"
        prefix = f"{committed_msg}; pushed" if committed_msg else "Pushed"
        return 0, f"{prefix} {ahead} commit(s) to {remote}/{branch}."

    if behind > 0:
        return 0, f"Fast-forwarded {behind} commit(s) from {remote}/{branch}; nothing to push."
    return 0, f"Clean and up to date with {remote}/{branch}."


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Auto-commit and push validated changes in research-records.")
    parser.add_argument("--repo-root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent)
    parser.add_argument("--branch", default="main")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-validate", action="store_true")
    parser.add_argument("--skip-push", action="store_true")
    args = parser.parse_args(argv)

    repo_root = args.repo_root.resolve()
    lock_path = pathlib.Path(tempfile.gettempdir()) / f"research-records-autosync-{repo_root.name}.lock"
    with lock_path.open("w", encoding="utf-8") as lock_file:
        try:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("Skipped: another autosync instance is already running.")
            return 0

        code, msg = sync_repo(
            repo_root,
            branch=args.branch,
            remote=args.remote,
            dry_run=args.dry_run,
            skip_validate=args.skip_validate,
            skip_push=args.skip_push,
        )
        stream = sys.stderr if code != 0 else sys.stdout
        print(msg, file=stream)
        return code


if __name__ == "__main__":
    raise SystemExit(main())
