---
name: hugging-face-quota
description: "Checks allowance and bounds cost before Hugging Face GPU or inference runs. Use for ZeroGPU Spaces, Inference Providers credits, resets and billing errors, not model downloads."
---

# Hugging Face quota

**Which meter pays?** Confirm the authorized task, route, exact Space or model/provider, calling identity and billing entity. Never switch accounts, providers or hardware to evade a limit. Diagnose read-only; don’t launch a GPU probe.

- **ZeroGPU Spaces:** visitor GPU-seconds, not the owner’s plan or dollar credits. Read [reference/zerogpu.md](reference/zerogpu.md) for live API checks, duration, size, executions and reset rules before admission.
- **Inference Providers:** refresh [pricing](https://huggingface.co/docs/inference-providers/pricing), authenticated [usage](https://huggingface.co/settings/inference-providers/overview) and [billing](https://huggingface.co/settings/billing). Check the monthly period and shared balance. Bound all input/output tokens or other billed units and retries at exact model/provider rates. HF routing can use eligible included credits; custom keys bill the provider directly.
- **Dedicated hardware, Jobs and Endpoints:** separate compute billing. Verify rates and enforceable runtime bounds independently.

## Admit or stop

Use existing secret storage, environment or SDK credentials. Keep headers in memory. Never print identity payloads, secrets or environment dumps, or place credentials in arguments, URLs, logs or artifacts. Allowlist only needed fields.

Serialize shared-account work unless reservations are coordinated. Subtract outstanding reservations not yet reflected in the balance. If the full authorized run fits verified included allowance and caps, record the budget and **execute promptly without asking again**. Disable implicit SDK, HTTP, queue and tool retries for one-shot work.

ZeroGPU overage can automatically consume monetary credits. Even with credits, PRO or `canPay`, require explicit service, billing entity and **total currency cap** for overage, purchases or paid use. Refresh prices and bound all attempts including unresolved reservations before each submission. Never auto-top-up. Stop on unknown rates, balance, unsafe concurrency or unenforceable caps. For contradictory state recheck once read-only. Report the failed check, account alias/tier, required vs available units and known reset. Don’t poll, schedule a wait or substitute paid service.

## Reconcile every attempt

Refresh immediately before submission and after terminal results. Submit once, retain the event ID and resume retrieval after timeouts. Unknown outcome means keep the full reservation and stop until resolved. Retry only a confirmed terminal attempt within authorization, retry budget and fresh allowance.

Keep a private UTC ledger outside shared files: alias, route, tier, before/after meter fields, declared sizes/durations, attempts, currency cap, IDs, outcomes, reserved, observed and unknown usage. A timeout doesn’t cancel billing; wall time isn’t charge and reset isn’t refund. Halt on unexplained deltas or unexpected `overquotaUsed` growth.
