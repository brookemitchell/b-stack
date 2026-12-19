---
name: durable-objects
description: Designs, implements and tests Cloudflare Durable Objects for per-entity coordination, SQLite storage, RPC, alarms and WebSockets. Includes binding and migration reviews.
---

# Durable Objects

Pick the smallest unit that must agree on every write. Route one room to `env.ROOMS.getByName(roomId)`, not all traffic to one global object. Keep stateless fan-out in the Worker. Persist the mapping for `newUniqueId()` and reopen via `idFromString()`.

1. Check [runtime APIs](https://developers.cloudflare.com/durable-objects/api/) against the compatibility date and generated types. Export a class extending `DurableObject<Env>` from `cloudflare:workers`. Match the binding's `class_name`; append a new tagged `new_sqlite_classes` migration for a new class. Never rewrite deployed migrations.
2. Prefer typed RPC for internal calls on supported dates (2024-04-03 onward). Authenticate before routing. Use WebSocket hibernation for idle connections; recover connection state after wake.
3. Initialize schema in the constructor. Reserve `ctx.blockConcurrencyWhile` for short async initialization, never external I/O or routine requests. Bind SQL parameters (`this.ctx.storage.sql.exec('SELECT * FROM items WHERE id = ?', id)`). Group dependent writes in a transaction without unrelated awaits. Persist before updating memory; eviction drops caches.
4. `setAlarm` replaces the object's single alarm. Persist pending jobs, schedule the earliest, handle retries idempotently and re-arm for the next job or `deleteAlarm` when empty.

Regenerate types and run focused [Workers runtime tests](https://developers.cloudflare.com/workers/testing/). Race two writes to one ID, check isolation across IDs and verify recovery after eviction. For alarms test replacement and duplicate delivery.
