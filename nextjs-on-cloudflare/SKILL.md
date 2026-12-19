---
name: nextjs-on-cloudflare
description: Chooses vinext or OpenNext and sets up, migrates or deploys Next.js apps on Cloudflare Workers. Not for unrelated Next.js maintenance.
---

# Next.js on Workers

Default to vinext for new Workers apps. Respect explicit adapter choices and preserve existing OpenNext during maintenance. Check required Next.js features against the [Cloudflare guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/) and installed versions; don't assume parity.

- **New app:** follow [vinext setup](https://github.com/cloudflare/vinext#starting-a-new-vinext-project) using `create-vinext-app` with the Cloudflare target. Migration tooling needs an existing project.
- **Existing app:** read the upstream [migrate-to-vinext skill](https://github.com/cloudflare/vinext/blob/main/.agents/skills/migrate-to-vinext/SKILL.md) and relevant references. Run compatibility checks first. Keep the current build runnable while comparing routing, server rendering, middleware and caching. Resolve blockers before switching scripts.
- **Workers build:** follow the [integration guide](https://github.com/cloudflare/vinext#cloudflare-workers). Use installed [upstream skills](https://github.com/cloudflare/vinext/tree/main/.agents/skills) or read them directly. Install with `npx skills add cloudflare/vinext` only if authorized.

Build and exercise representative routes, static assets and bindings under workerd. Compare status, redirects and rendered content with the original app. Confirm deployment target and approval before publishing.
