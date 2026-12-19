---
name: sandbox-migrate-to-next
description: Ports a stable Cloudflare Sandbox SDK app to @cloudflare/sandbox@next when requested. Not for stable cleanup, new projects or apps already on preview.
---

# Port Sandbox to preview

Stable and preview protocols are incompatible in both directions. Port locally first. Leave a self-deployed bridge on stable. Production cutover requires separate agreement to interrupt running jobs, streams and terminals.

1. Audit with the [replacement map and examples](reference/port.md). Check the [migration guide](https://developers.cloudflare.com/sandbox/1-0-preview/migrate/) and installed types for ambiguous calls. Match the Worker dependency and Docker image (`next`, `next-python` for Python, or matching pinned prereleases).
2. Remove transport selection and sessions. Pass argv and `cwd` per process. Await `output()` or readiness after launch. Use explicit shells for trusted syntax only, terminals for input, numeric kill signals and `withInterpreter` for interpreter calls. Separate tenants by sandbox ID. Leave credentials in Worker outbound handlers.
3. Re-run the audit and typecheck. Exercise completion, failures, long jobs, terminals and interpreter as applicable. Distinguish wait cancellation (process still running), stale IDs, unavailable containers and interrupted RPCs; never blindly repeat side effects.
4. Verify on an authorized staging target. Before production confirm account, environment, downtime and a matched rollback pair. Check installed Wrangler help and [rollout rules](https://developers.cloudflare.com/containers/platform-details/rollouts/). Deploy both together with `wrangler deploy --containers-rollout=immediate` and `rollout_active_grace_period` zero. Never roll gradually across this boundary.

Discard pre-cutover process and terminal IDs. Verify active image and Worker versions, then repeat the smoke checks. Report cutover as pending if only the code was ported.
