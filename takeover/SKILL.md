---
name: takeover
description: "Finishes inherited work when asked to take over a PR, branch or Amp thread. Preserves contributor credit. For a recap use catch-up."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/takeover/SKILL.md
  upstream-revision: 92e38e2cf677a84a142e8df296861c588542135c
---

# Takeover

Inherit the goal and credit. Verify the implementation yourself.

1. Read the PR, reviews and later user corrections. For Amp, use `read_thread` with full context and `download_thread_changes` for unpushed work. Compare with the live head and local edits before applying anything. Leave the source thread and PR alone unless instructed otherwise.
2. For a replacement PR, carry original commits onto a new branch. For local work, start from the fetched base. Honor requested stacked or in-place work. Keep your fixes separate. Use `modernize` on the continuation, within its delivery permissions.
3. Preserve authors and co-author trailers through squash. Use `manage_amp` → `git_identity` → `add-coauthor` for workspace members. Credit contributors in the PR or commit and link the source where safe. Never guess identities.
4. Reproduce the failure, finish missing behavior and check the real workflow. Recheck the source for newer fixes. For a requested PR use `file-pr`, then `babysit-pr`. Use `leaving-pr-comments` for replies. Ship only through the authorized project flow.

Link the result. Separate inherited work from your fixes, then give proof, credit, delivery state and any blocker.
