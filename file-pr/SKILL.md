---
name: file-pr
description: "Opens or updates a GitHub PR when asked or when the authorized delivery path requires one. Skip direct-to-main shipping."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/file-pr/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# File PR

Check the actual base, full diff and existing PRs for this head before pushing. Reuse a matching open PR. Preserve the author's edits and follow the repo's template and title conventions.

Write a title that could be the merge commit. Open with the problem and what now works:

> Starting a thread from an existing worktree ignored your default. New threads now use your saved preference.

Add a short **Verification** section with the observed result, gaps and any regression test kept. If none, say `Tests kept: none` and give the reproduction instead. End with `Created with <model> in Amp.` Include contributing models by verified display name, or just Amp if unknown. Link this thread and useful captures only when safe for the audience. Check for private details and secrets. Never widen access to attach evidence.

Open ready for review unless a draft was requested. If GraphQL is exhausted, confirm no PR was created before using `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. Verify the returned PR and head. Follow `babysit-pr` for exact-head CI and review subscriptions, continuing active monitoring when requested. Use `leaving-pr-comments` for necessary replies only.
