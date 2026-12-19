---
name: agents-sdk
description: Builds, debugs and reviews Cloudflare agents using the agents package, including synced state, callable RPC, streaming chat, scheduling and MCP.
---

# Cloudflare Agents SDK

Choose the instance boundary first. A room shares state; a private conversation must not. Authorize the caller for the instance before routing and check permissions on callable methods.

1. Check installed `agents` and chat peers against the relevant [SDK docs by topic](reference/docs.md). Export each agent class, bind it as a Durable Object and append a fresh `new_sqlite_classes` migration for new classes. Check `nodejs_compat` and the `AI` binding for Workers AI. Leave `experimentalDecorators` off for `@callable()`.
2. Route `/agents/chat-room/lobby` to `ChatRoom` named `lobby`. Await `routeAgentRequest(request, env)` before applying a 404 fallback. For custom routing use `getAgentByName`. Match the client instance in `useAgent` or `AgentClient`.
3. Use `setState` for persisted client-visible state, `validateStateChange` for incoming writes and parameterized `this.sql` for private records. Keep secrets out of broadcasts. For chat check `AIChatAgent`, `useAgentChat`, tool approvals and resumable streaming together.
4. Use `schedule` for delay/cron, `scheduleEvery` for intervals, `queue` for FIFO, `AgentWorkflow` for durable steps. Check installed `runFiber`/`stash` support before relying on eviction recovery. Make retried effects idempotent.

Regenerate binding types and typecheck. Exercise a real client reconnect: the same instance recovers state, a different instance sees none of it, and unauthorized writes fail. For streams check that resuming does not repeat a tool effect.
