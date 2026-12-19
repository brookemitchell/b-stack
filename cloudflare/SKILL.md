---
name: cloudflare
description: Chooses Cloudflare services for an architecture or workload, even when the user only describes a need like uploads or background jobs. For known products use the specialist skill.
---

# Choose a Cloudflare service

Start with the constraint that changes the choice. Keep the existing stack unless the request calls for a migration. Name what each added service does; omit anything without a job.

- **Sites and APIs:** Workers plus [Static Assets](https://developers.cloudflare.com/workers/static-assets/) for new sites. Keep existing Pages. Use `nextjs-on-cloudflare` for Next.js, `workers-best-practices` for handlers and `wrangler` for configuration.
- **Data:** R2 for files, D1 for relational queries, Hyperdrive for existing Postgres/MySQL, KV for read-heavy data that tolerates stale reads. For coordinated writes per entity use `durable-objects`. Start application caching with [Workers Cache](https://developers.cloudflare.com/workers/cache/); check invalidation and limits before falling back to Cache API or KV.
- **Jobs:** Queues absorb bursts; Workflows resume multi-step jobs; Cron triggers recurring starts.
- **AI:** Workers AI for inference, AI Search for managed retrieval, Vectorize for custom indexing, `agents-sdk` for stateful chat and tools. Dynamic Workers isolate generated Worker code; Linux shells need Sandbox (`sandbox-next` for new apps, `sandbox-stable` for existing stable apps). Check egress, bindings and resource limits for untrusted code.
- **Access and abuse:** `cloudflare-one` for private traffic and employee access, `turnstile-spin` for form bots. Use `cloudflare-email-service` for transactional mail and routing.

For other workloads search [the product map](reference/products.md) by need. Check [current docs](https://developers.cloudflare.com/directory/) for plan access, price, limits and security requirements before promising a fit. Match APIs to installed versions and Wrangler schema. For implementation, exercise the request across the selected services.
