---
name: sandbox-next
description: Builds new Cloudflare Sandbox projects and maintains SDK 1.0 preview apps using @cloudflare/sandbox@next. For a stable port use sandbox-migrate-to-next.
---

# Sandbox preview

Match the resolved Worker SDK and Docker image (`next`, `next-python` or the same pinned prerelease). Stop on mixed protocols. Existing stable apps and self-hosted bridges use `sandbox-stable`. Check installed types and the relevant [preview API or example](reference/docs.md).

`exec` starts a process. It does not wait for success.

```ts
const proc = await sandbox.exec(["npm", "test"], { cwd: "/workspace/app" });
const { stdout, exitCode } = await proc.output({ encoding: "utf8" });
```

- Pass argv, `cwd` and nonsecret `env` per launch. Only use an explicit shell for trusted shell syntax. For input use `createTerminal` and `connect`; handles have no stdin.
- Stream `logs`, wait for readiness with `waitForPort` or `waitForLog`, then `waitForExit` or `kill`. Aborting a wait leaves the process running; bound execution with remote timeout or explicit termination.
- Lookups do not start containers. Expect null or empty lists. IDs expire on replacement; persist job inputs and progress. Reconcile interrupted RPCs before replaying effects; distinguish unavailable containers, stale IDs and wait timeouts.
- Separate tenants by authorized sandbox ID. Keep credentials in Worker outbound handlers, never `setEnvVars` or launch options. For production preview URLs verify custom-domain wildcard DNS.

Typecheck and exercise success, nonzero exit and the affected lifecycle (e.g. terminal reconnect after replacement).
