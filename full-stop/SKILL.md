---
name: full-stop
description: "Prepares a change for the user to ship or merge on ‘full stop’. Never lands it. Skip punctuation, quotations and requests to halt work."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/full-stop/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Full stop

Load `full-send` for **Prepare** and read its landing criteria as checks only. Never push the base, merge, queue, enable auto-merge, deploy or delegate those actions.

- Direct-to-main: leave verified commits local on the freshly fetched base. Reproduce CI locally. Report remote-only gaps instead of pushing a branch to run CI.
- PR: before work and each push, ensure this task's PR cannot land automatically. Disable its auto-merge and remove it from the queue if authorized, reporting that change. If uncertain, hold the push. Update only this task's branch, using an exact pre-rebase lease for rewrites. Use `file-pr` and `babysit-pr` through review and CI. Verify the PR remains open, ready for review and outside the queue.

Fetch again before handoff. Recheck affected behavior, review and readiness if the base or head moved. Report **Ready to ship**, **Ready to merge**, **Waiting for required approval** if that's the sole blocker, or **Blocked** with the next action. Link the commits or PR, name the base, proof, review and deployment implications. Say what actually landed if someone else merged. Retire only temporary listeners you own that are no longer needed.
