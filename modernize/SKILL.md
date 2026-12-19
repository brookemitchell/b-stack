---
name: modernize
description: "Updates a stale PR or branch for ‘modernize’, ‘modernise’ or rebase requests. For status alone use catch-up."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/modernize/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Modernize

Decide whether the change still belongs before rebasing. A clean rebase can restore a bug.

Fetch the actual base and head, unshallowing if necessary. Record the head repo, branch, SHA and merge base. Use a disposable worktree if the checkout is dirty or busy. Read the original goal, full diff, reviews and checks. Compare changes since divergence, including merged fixes and competing PRs. Look for moved ownership, new invariants and deleted APIs.

- **Close:** The problem is gone or the change would undo a newer decision. Cite evidence. Recommend closure without closing, deleting or rebasing.
- **Rework:** The goal survives but the design conflicts. Explain the smallest rewrite. Only implement it if requested.
- **Modernize:** Rebase onto the fetched base. Reassess if conflict resolution changes intent. Inspect `git range-diff <old-base>..<old-head> <new-base>..HEAD` and the final diff, then run focused checks.

Leave local work local. For an authorized PR update, push only the verified PR branch with `--force-with-lease=refs/heads/<branch>:<recorded-sha>`. If the lease fails, fetch and reassess. Never push the base, merge, retarget or post unsolicited comments. Use `leaving-pr-comments` for requested replies.

Lead with the verdict and reason. Link the work, report what changed upstream, checks, push state and the next decision.
