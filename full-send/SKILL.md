---
name: full-send
description: "Proves, reviews and delivers work on ‘full send’ or ‘ship and archive’. Archives only when requested and verified. For preparation alone use full-stop."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/full-send/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Full send

Only act on a direct “full send” or “ship and archive” request, never a quote, example or skill reference. `full-stop` uses preparation and readiness checks only. None grants deployment, data deletion, unrelated fixes or approval bypasses. Respect narrower delivery instructions.

## Prepare

1. Resolve delivery from the request, repo guidance and Amp Ship settings. Default to direct-to-main for Ship. Use a PR for Push to Branch, required PRs or explicit PR requests. Respect branch protection and custom flows. Resolve material conflicts before pushing.
2. Fetch the actual base, record its SHA and inspect all outgoing commits and worktree changes. Isolate unrelated work. Use a separate branch for PRs. Inspect workflows and hosting integrations before any push or merge. If it would deploy without authorization, hold that action and ask.
3. Finish the smallest complete change. Rebase onto the fresh base and inspect the final diff. Reproduce the failure before and after, run affected CI checks, and exercise UI or runtime changes directly. Use a clean install for dependency failures. Keep a regression test when it catches a realistic gap. Follow repo and tool permissions.
4. Run `sol-loop` before publishing. Fix real findings. Repeat affected checks and review after behavior changes. Proceed only with proof for the outgoing diff and current approval or an explicit user decision on disputed items.

## Land

- Direct: confirm only task commits sit above the fresh base. Push `git push origin HEAD:<base>`. If the base moved, fetch, rebase and recheck. Never force the base. Use `babysit-pr` for that exact SHA. Fix regressions with new verified commits.
- PR: use `file-pr` then `babysit-pr`. For rebases only, lease this task's branch against the head recorded before rebase. Recheck the live head, current base, required checks, approvals, outstanding changes requested, bot findings and mergeability. Merge only the reviewed SHA when current, green, approved and all blocking findings addressed. Use the repo method without bypasses. Queue entry is not a merge. Confirm the merged commit.

## Verify and hand off

Confirm the target contains the intended result and check CI for the actual landed revision, including squash or queue commits. When deployment is authorized, check the live revision and exercise the changed path safely. Use `irrefutable-proof` for deeper runtime verification. Only deploy manually when requested. Report the commit or PR link, proof, review, CI, deployment state and any blocker. Send findings to the coordinating thread before archiving.

Only archive on explicit request. Keep the thread open for failed or pending checks, missing approvals, an unmerged PR, unresolved local work, active children, ongoing watches or an unverified requested deployment. Recheck ownership and new messages with `get_thread_status`. When clear, call `update_thread` with `archived: true` for this thread alone, without forcing or removing the worktree. Verify the result. If blocked, report the one next action.
