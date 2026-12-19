---
name: wrangler
description: Runs and troubleshoots Cloudflare Wrangler commands for local development, environments, bindings, secrets, deployments, rollback and resource management.
---

# Wrangler

Resolve the target before any write: account (`whoami`), Worker, environment, source config, resource ID and local versus remote. Local dev can use live bindings. Confirm authorization before provisioning, deploying or touching remote data.

1. Use project scripts and the pinned Wrangler for routine commands. Check `wrangler <command> --help`, installed `wrangler/config-schema.json` and the relevant [command](https://developers.cloudflare.com/workers/wrangler/commands/) or [config](https://developers.cloudflare.com/workers/wrangler/configuration/) docs. Surface required upgrades instead of silently switching versions.
2. Edit source, not generated config. For new projects prefer `wrangler.jsonc` and today's compatibility date. Test before advancing existing dates. Check non-inherited vars and bindings per environment. With Cloudflare Vite set `CLOUDFLARE_ENV` at dev/build time; deploying cannot retarget flattened output.
3. Reconcile dashboard routes and variables before deploy. Missing resource IDs can provision new resources. Check [rollback limits](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/): reverting code does not restore data.
4. Use trusted tools and protected stdin or interactive input for [secrets](https://developers.cloudflare.com/workers/configuration/secrets/), never argv, logs or source. Ignore local secret files; check precedence and `secrets.required`. Local files aren't uploaded. `secret put` and `secret delete` deploy immediately; use `versions secret` for staged changes.

Regenerate `wrangler types` after binding changes and typecheck. Build and use `wrangler deploy --dry-run` where supported. Report target and packaging separately from runtime verification; only an authorized smoke test checks live bindings.
