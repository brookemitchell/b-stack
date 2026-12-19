---
name: sandbox-stable
description: Maintains stable Cloudflare Sandbox SDK apps and self-deployed bridges, including command sessions, streaming and deprecated API cleanup without a preview migration.
---

# Sandbox stable

Check the resolved `@cloudflare/sandbox` version and Docker image together. Both must be stable. New or preview apps use `sandbox-next`; only port on request with `sandbox-migrate-to-next`. Keep the self-deployed bridge stable.

- `const result = await sandbox.exec("npm test")` waits for completion. Check `exitCode`, `stdout` and `stderr`. Do not interpolate untrusted input or use preview argv/handle APIs.
- Use `startProcess` for services and `execStream` for incremental output. Use sessions for persistent `cwd` and environment, `sandbox.terminal(request)` for interactive access. Check [stable docs and examples](reference/docs.md) against installed types.
- Prefer RPC for tunnels or binary streams. For [deprecation cleanup](https://developers.cloudflare.com/sandbox/guides/2026-deprecation/) align stable package and image first; audit transport settings, default sessions, exposed ports and stream helpers.
- Authorize separate sandbox IDs per tenant. Keep live credentials in Worker outbound handlers, not sandbox environment variables. Check custom-domain wildcard DNS for production preview URLs.

Typecheck and run a successful and failing command. Test session continuity, stream completion or service readiness when touched.
