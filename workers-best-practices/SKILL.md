---
name: workers-best-practices
description: Writes and reviews production Cloudflare Workers handlers, runtime contracts, security and observability. For CLI operations use wrangler.
---

# Workers runtime review

Judge behavior against the deployed compatibility date and flags, installed Wrangler schema and generated types. Verify changing limits and APIs in [Workers docs](https://developers.cloudflare.com/workers/). Use today for new Workers; review compatibility changes and test before advancing existing targets.

- **Bindings:** prefer bindings over REST. Generate `Env` with `wrangler types`; fix mismatches rather than casting. Extend platform classes and access `this.env` in methods. Check serialization separately for Queues, [Workflow steps](https://developers.cloudflare.com/workflows/build/rules-of-workflows/), storage and WebSockets.
- **Lifetime:** keep mutable request state and I/O out of module globals. Stream unbounded bodies. Return or await work; attach bounded background work to `ctx.waitUntil()` without detaching the method. Handle failures explicitly instead of defaulting to `passThroughOnException`.
- **Security:** use Workers secrets, Web Crypto randomness and timing-safe secret verification. Never log credentials or request bodies by default.
- **Production:** check [logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/) and [traces](https://developers.cloudflare.com/workers/observability/traces/) separately. Enable `observability.enabled` and `observability.traces.enabled`, sample for traffic volume and log structured errors.

Typecheck changed contracts and run focused runtime tests, including the failure path. In reviews cite the affected handler, consequence and smallest correction; don't expand a narrow change into a platform audit.
