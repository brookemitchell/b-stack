---
name: sol-loop
description: "Runs bounded independent GPT Sol review for ‘sol loop’, full-send or full-stop. Use council for three providers."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/sol-loop/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Sol loop

Use one independent reviewer thread, never a same-model `Task` substitute. Find the newest standard GPT Sol with `list_agent_modes` unless the user named another model. Report unavailable models or forbidden threads. Do not push during review.

## Deliver the diff

1. Inspect `git status --short`, fetch the actual base and confirm the PR head if applicable. Use the merge base against the fetched target, or `HEAD` for uncommitted-only review. Unshallow as needed. Isolate unrelated edits and check scoped untracked files for secrets. Run covering checks and note pre-existing failures.
2. New orbs see the default branch. From the repo root run `bash <skill-dir>/scripts/make-review-patch <base-sha> "$(git rev-parse --absolute-git-dir)/review-1.patch" -- <scoped-paths>`. Inspect the patch before transfer. The base must be fetchable and the patch inside the workspace. For a published diff, reviewers can fetch the exact base and head instead. Report inaccessible or oversized private changes rather than publishing them.
3. Use `create_thread` with the selected model, `intent: independent-review` and the correct project. For local changes tell the reviewer the patch will follow. Use `upload_thread_file` (4 MiB maximum) to send `review-1.patch`, then `send_thread_message` with the brief. For each round have the reviewer apply that round's full patch with `git apply --index` in a fresh disposable checkout at the exact base. If application fails, report the mismatch.
4. Give the repo, base, goal, exclusions and checks. Request read-only review of the diff and callers. No tracked edits beyond patch setup, commits, pushes, public comments, subscriptions or delegation. Ask for APPROVE or CHANGES, stable finding IDs, severity, file:line, failing case and smallest fix. Flag needless code and tests. Ask for a test only with a realistic regression existing coverage misses.

Have reviewers reply via `send_thread_message` to the originating thread. Do not also call `wait_for_threads`. Freeze reviewed files until replies arrive. Silence or failure is not approval.

## Resolve findings

Verify each blocker (broken intent) and should-fix (real caller bug). Fix narrowly when authorized or dispute with evidence. Decline nits in one line. Recheck behavior and diff size. Reuse the reviewer and base with a new numbered patch and the finding ledger. Revisit only changed behavior and unresolved IDs. Skip extra rounds for nits or formatting alone.

Allow three rounds, up to five for unresolved security, permissions, data loss or concurrency risks or on request. Stop on repeated disagreement. Approval requires the current behavior diff and no outstanding substantive findings. Report both sides if stuck. Remove only patches you created.

Report model, reviewer link, rounds, verdict, diff size change and remaining findings. For an authorized PR update put the verdict above attribution. Return to the caller's delivery rules.
