# Clean up Amp threads

Leave the user with fewer open loops. Resolve what you can and collect the remaining decisions in one reply. A preview, audit or status request means no writes, messages or wake-ups.

## Bound the sweep

Default to the current Space when identifiable. Use its thread list or a confirmed Space root. For a thread family, follow `find_thread` with `parent:<id>` recursively, including archived intermediates. For an explicit account-wide sweep use `author:me archived:false`. Follow pagination, deduplicate IDs and snapshot scope before acting. Parentage finds descendants, not proof of current Space membership. Never substitute a matching repo, title or account for a Space. If membership is unclear, limit actions to confirmed members, report partial coverage or ask once for the scope. Inline subagents belong to their parent; only separate threads can be archived.

Use `get_thread_status` and the latest instructions and results. Use `read_thread` with full context where needed. Group duplicate efforts by actual outcome, PR and branch. Check whether the parent received each useful result. Idle, old or closed does not mean finished. Never publish private findings into a shared Space.

## Decide once per outcome

- **Leave running.** Skip the coordinator, Space itself, other owners, pinned or snoozed threads, active work, ongoing watches and scheduled jobs. Surface approvals, errors or unanswered questions without dismissing dialogs.
- **Archive.** Archive completed research and reviews once their findings are delivered, and landed or superseded work with no unique changes, pending checks, follow-ups or dependencies. Verify live delivery and source checkout evidence for code. If local state is unknown, keep it open. Archive preserves the transcript but stops events. Never delete threads, remove worktrees, discard unique changes or close PRs as part of a sweep.
- **Ship, then archive.** For finished, still-needed work, act only under an existing, applicable shipping instruction or an explicit “clean up and ship ready work”. Recheck ownership, scope, activity and holds first. Use `send_thread_message` to have the owning thread verify its diff, review, checks and deployment permissions, follow the authorized delivery path and report back. Pass the `ship` prompt only when explicitly requested. Serialize overlapping deliveries and recheck the base. Verify landing and required CI before archiving. A sent request, opened PR or queued merge is not delivery. Don’t send duplicate requests on retries.
- **Catch me up.** Keep the rest open. For unique work, uncertain ownership, missing authority or conflicting changes, name the value at stake and recommend one action. Batch related decisions instead of asking thread by thread.

Handle children before parents. Immediately before each archive, recheck `viewerOwnsThread`, activity, scope and new messages. If unchanged and safe, call `update_thread` with that ID and `archived: true`, then verify. Never force through active children. Reassess unexpected children separately. Continue independent work after failures.

Lead with what needs the user, or “Nothing needs you.” Give verified counts for shipped, archived, still running and held. Distinguish pending from completed. Link only exceptions and useful results. For each decision: why it matters, what remains and your recommended next move.
