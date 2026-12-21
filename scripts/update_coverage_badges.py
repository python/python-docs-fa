#!/usr/bin/env python3
"""
scripts/update_coverage_badges.py

Generate shields.io endpoint badge JSON files for each active Python version
branch (for example 3.14 and 3.15) under ``.github/badges/``. Each branch's
overall translated percentage is computed from its ``.po`` files, so the
coverage badges shown in README.md stay up to date without hard-coded
percentages in the Markdown.

The current working tree is used for the checked-out branch; every other
branch is read from the remote (default: ``origin``). Badge files are only
rewritten when their contents change.

Requires: pip install polib

Usage:
    python3 scripts/update_coverage_badges.py
    python3 scripts/update_coverage_badges.py --branches 3.14 3.15
"""
import argparse
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import polib

REPO_ROOT = Path(__file__).resolve().parent.parent
BADGE_DIR = REPO_ROOT / ".github" / "badges"
VERSION_RE = re.compile(r"^\d+\.\d+$")


def run_git(*args, **kwargs):
    return subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        check=True,
        **kwargs,
    )


def scan_po_tree(root: Path):
    translated = fuzzy = untranslated = 0
    for path in sorted(root.rglob("*.po")):
        if ".git" in path.parts or ".cpython-src" in path.parts:
            continue
        po = polib.pofile(str(path))
        translated += len(po.translated_entries())
        fuzzy += len(po.fuzzy_entries())
        untranslated += len(po.untranslated_entries())
    return translated, fuzzy, untranslated


def scan_ref(ref: str):
    with tempfile.TemporaryDirectory(prefix="coverage-badge-") as tmp:
        proc = subprocess.Popen(
            ["git", "archive", "--format=tar", ref, "*.po"],
            cwd=REPO_ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        try:
            with tarfile.open(fileobj=proc.stdout, mode="r|") as archive:
                try:
                    archive.extractall(tmp, filter="data")
                except TypeError:  # Python < 3.12
                    archive.extractall(tmp)
        finally:
            if proc.stdout is not None:
                proc.stdout.close()
            stderr = proc.stderr.read().decode("utf-8", "replace") if proc.stderr else ""
            if proc.stderr is not None:
                proc.stderr.close()
            returncode = proc.wait()
        if returncode != 0:
            raise RuntimeError(f"git archive {ref} failed: {stderr.strip()}")
        return scan_po_tree(Path(tmp))


def discover_branches(remote: str):
    prefix = f"{remote}/"
    result = run_git(
        "for-each-ref",
        "--format=%(refname:short)",
        f"refs/remotes/{remote}",
        text=True,
        stdout=subprocess.PIPE,
    )
    branches = []
    for ref in result.stdout.splitlines():
        ref = ref.strip()
        if ref.startswith(prefix):
            branch = ref[len(prefix) :]
            if VERSION_RE.match(branch):
                branches.append(branch)
    return sorted(branches, key=lambda value: tuple(map(int, value.split("."))))


def current_branch():
    result = subprocess.run(
        ["git", "symbolic-ref", "--quiet", "--short", "HEAD"],
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def resolve_ref(branch: str, remote: str):
    for candidate in (f"refs/remotes/{remote}/{branch}", f"refs/heads/{branch}"):
        result = subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", candidate],
            cwd=REPO_ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if result.returncode == 0:
            return candidate
    raise RuntimeError(f"ref not found for branch {branch!r} (remote {remote!r})")


def badge_color(percent: float):
    if percent >= 99.0:
        return "brightgreen"
    if percent >= 90.0:
        return "green"
    if percent >= 75.0:
        return "yellowgreen"
    if percent >= 50.0:
        return "yellow"
    if percent >= 25.0:
        return "orange"
    return "red"


def write_badge(branch: str, percent: float):
    payload = {
        "schemaVersion": 1,
        "label": "translation",
        "message": f"{percent:.1f}%",
        "color": badge_color(percent),
    }
    content = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    target = BADGE_DIR / f"coverage-{branch}.json"
    rel = target.relative_to(REPO_ROOT).as_posix()
    if target.exists() and target.read_text(encoding="utf-8") == content:
        print(f"{rel} already up to date ({payload['message']})")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"Updated {rel}: {payload['message']} ({payload['color']})")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--branches",
        nargs="+",
        help="branch names to update (default: all remote version branches)",
    )
    parser.add_argument(
        "--remote",
        default="origin",
        help="remote to discover/read other branches from (default: origin)",
    )
    args = parser.parse_args()

    branches = args.branches or discover_branches(args.remote)
    if not branches:
        print(f"No version branches found on remote {args.remote!r}.")
        sys.exit(1)

    checked_out = current_branch()
    for branch in branches:
        if branch == checked_out:
            counts = scan_po_tree(REPO_ROOT)
        else:
            counts = scan_ref(resolve_ref(branch, args.remote))
        translated, fuzzy, untranslated = counts
        total = translated + fuzzy + untranslated
        percent = (translated / total * 100) if total else 100.0
        print(
            f"{branch}: {translated} translated, {fuzzy} fuzzy, "
            f"{untranslated} untranslated ({percent:.1f}%)"
        )
        write_badge(branch, percent)


if __name__ == "__main__":
    main()
