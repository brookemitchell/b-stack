---
name: council
description: "Runs independent three-provider review for ‘council’ or ‘council 9’ (target score out of 10). Use sol-loop for one reviewer."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/council/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Council

Seat three reviewers in parallel with `create_thread` and `intent: independent-review`. Use named members first. Otherwise use `list_agent_modes` to select the newest available Claude Opus, GPT Astra and flagship Gemini (non-Flash), high effort where supported. Skip Pro and special-key modes by default. Report unavailable members or thread restrictions instead of silently substituting. `Task` cannot select providers.

1. Freeze one version. Include the question or design directly. For code, check existing feedback and run relevant checks. Use `sol-loop`'s **Deliver the diff** instructions for each reviewer, keeping the council models. Give all three the same intent, scope and evidence, without sharing verdicts.
2. Request independent read-only findings with evidence, minimal fixes and a score out of 10 for code or `council N`. Ask which tests are redundant. Require a concrete missed regression before recommending new ones. Each reviewer replies via `send_thread_message` to this thread. No edits, nested delegation, subscriptions or public actions. Do not also wait with `wait_for_threads`.
3. Check claims as they arrive. Wait for all three before changing anything. For feedback only, report disagreements and a recommendation. When fixes are authorized, address verified defects, rerun checks and send the same reviewers the updated version. Stop at agreement or the requested score with no blockers. Default to three rounds maximum. Report unresolved disagreement or missing scores honestly. Never grow scope to buy points.

Report links, actual model labels and scores by round (`no score` when absent). If authorized to update a PR, put the score table above attribution in its description. Council alone grants no publishing or shipping.
