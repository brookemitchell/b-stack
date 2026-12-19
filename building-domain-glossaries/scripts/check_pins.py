#!/usr/bin/env python3
"""List glossary entries whose pinned deciding sources moved since their pins.

Usage: check_pins.py GLOSSARY.md [REPO_ROOT]

A pin is a one-line HTML comment under an entry:
  <!-- pin: path · symbol + path2 · symbol2 @ COMMIT; yes: ...; near miss: ... -->
The symbol is optional and must appear literally in that file. A source counts as
moved when the working tree differs from the pin commit, committed or not.
Entries under a heading starting "## Retired" are tombstones and need no pins.
Prints only entries to recheck and exits 1 if any.
"""

import re
import subprocess
import sys
from pathlib import Path

PIN = re.compile(r"<!--\s*pin:\s*(.+?)\s*@\s*([0-9a-f]{7,40})\s*;(.*?)-->")
TITLE = re.compile(r"^\*\*(.+?)\*\*")
LINK = re.compile(r"\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)")


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)


def check(root, deciders, commit):
    if git(root, "cat-file", "-e", f"{commit}^{{commit}}").returncode:
        return [f"pin commit {commit} not found"]
    problems = []
    for decider in deciders.split(" + "):
        path, _, symbol = (s.strip() for s in decider.partition(" · "))
        file = root / path
        if not file.exists():
            problems.append(f"{path}: missing")
            continue
        if symbol and symbol.lower() not in file.read_text(encoding="utf-8", errors="replace").lower():
            problems.append(f"{path}: symbol '{symbol}' not found")
        if git(root, "diff", "--quiet", commit, "--", path).returncode == 1:
            latest = git(root, "log", "-1", "--oneline", f"{commit}..HEAD", "--", path).stdout.strip()
            problems.append(f"{path}: changed since pin" + (f", latest {latest}" if latest else " (uncommitted or off-branch)"))
    return problems


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    glossary = Path(sys.argv[1]).resolve()
    if len(sys.argv) > 2:
        root = Path(sys.argv[2]).resolve()
    else:
        top = git(glossary.parent, "rev-parse", "--show-toplevel")
        if top.returncode:
            sys.exit("Not in a git repository; pass REPO_ROOT.")
        root = Path(top.stdout.strip())
    title, pinned, unpinned, flagged = None, 0, [], 0
    for n, line in enumerate(glossary.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## ") and line[3:].lower().startswith("retired"):
            break
        if m := TITLE.match(line):
            if title:
                unpinned.append(title)
            title = LINK.sub(r"\1", m.group(1)).strip().rstrip(".")
            continue
        if not (m := PIN.search(line)):
            continue
        if not title:
            flagged += 1
            print(f"line {n}\n  orphan pin with no entry above it\n")
            continue
        pinned += 1
        problems = check(root, m.group(1), m.group(2))
        if problems:
            flagged += 1
            print(f"{title}\n  " + "\n  ".join(problems) + f"\n  rerun: {m.group(3).strip()}\n")
        title = None
    if title:
        unpinned.append(title)
    for t in unpinned:
        print(f"{t}\n  no pin\n")
    print(f"{pinned} pinned, {flagged} to recheck, {len(unpinned)} unpinned")
    sys.exit(1 if flagged or unpinned else 0)


if __name__ == "__main__":
    main()
