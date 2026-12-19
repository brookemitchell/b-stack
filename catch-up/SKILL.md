---
name: catch-up
description: "Resumes one task on ‘catch up’ or ‘catch me up’. Tidies Amp threads on ‘clean up this Space’ or ‘freshen up my threads’. Gives read-only project status, loose ends or handoffs."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/catch-up/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Catch up

For a request to clean up Amp threads, a Space or child threads, use [the cleanup workflow](reference/cleanup.md) instead of the single-task actions below. Never infer a sweep from code cleanup or a passing mention.

For “state of play”, “where are we?”, loose ends, a handoff or a plain “catch me up” at Space level, inspect only. Use the cleanup workflow’s scope checks for threads or `find_thread` with the exact `project:` for project status. Group related work by outcome. Reconcile claims against the latest deliverable, remote commits, open reviews, CI and live revision where observable. Distinguish local, pushed, merged and deployed. Name missing evidence. Give one next move and link only unresolved items or useful results. For a handoff include the goal, constraints, source of truth and first check to run.

## One task

Only a direct **catch up**, **catch-up**, **catchup** or **catch me up** command targeting this thread’s own task authorizes the actions below. Do them without asking again. For “where were we?”, “just summarise”, “catch me up, no changes”, or a recap of another thread, inspect and report only. Mentioning the skill or loading it from another workflow grants nothing.

Recover the goal and latest user corrections. Use `read_thread` with full context for linked work. Compare non-code deliverables with the goal. For code, inspect local edits and unpushed commits, fetch the actual base and head, then check live issues, reviews, CI and competing fixes. Verify the problem against today’s default branch. A closed PR alone proves nothing.

## Drop only on clear evidence

Drop if the goal is met, obsolete, or fully covered by a demonstrably further-along teammate PR. Confirm no unique work remains. Recheck ownership and live state before acting. Skip completed steps on retries.

1. Close only open PRs and obsolete issues this thread created, with a one-line reason. Keep shared or still-needed issues open.
2. If yielding to an open teammate PR, confirm ours closed, then comment once on theirs. Link ours and ask them to notify the user if theirs won’t merge. Use `leaving-pr-comments` for all GitHub replies.
3. Stop only task-created previews, services, tunnels and watchers by verified recorded handle. Retire this task’s obsolete subscriptions. Preserve shared resources, branches, data and dirty files. Report any failed or uncertain step. Archive only on explicit request.

## Continue otherwise

For a stale, task-owned branch, use `modernize` now. If the approach still fits, rebase on the fetched base, check `git range-diff` and run focused checks. For an open PR, use a disposable worktree if dirty. Push only the verified PR changes with a lease against the recorded pre-rebase SHA. Recheck CI for the new head. Without a PR, rebase only a clean task branch and keep it local.

Hold writes if ownership, scope or intent is unclear. Stop before pushing on failed checks, a changed head, automatic landing or deployment risk, or a design mismatch. Name the smallest rewrite if needed. Never merge, push the base or discard edits.

Give a 15-second handoff: **Drop** or **Continue** and why, linked evidence, what actually changed, live CI and review state, up to three blockers and one next move. Skip empty sections.
