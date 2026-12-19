# ZeroGPU admission

Refresh [Space hardware, tiers and overage](https://huggingface.co/docs/hub/spaces-zerogpu), [Hub API schema](https://huggingface.co/.well-known/openapi.json) and [reservation mechanics](https://github.com/huggingface/skills/blob/main/skills/huggingface-zerogpu/references/how-quota-works.md) for each plan. Verify current limits and effective-size billing rather than relying on examples.

1. Privately GET both paths on `https://huggingface.co` with the execution credential. Verify the Space receives that identity, not an anonymous request.
   - `/api/whoami-v2`: `isPro`, organization plan and `canPay`. False doesn’t block included use; true doesn’t authorize payment.
   - `/api/spaces/zero-gpu/quota`: `base`, `current` (included effective seconds left), `resetsAt`, `overquotaUsed`, optional `runs`. Record missing optional fields as unknown. A null reset is valid before first use. The fixed 24-hour window starts at first GPU use, not midnight or last activity. Execution counts reset independently.
2. Inspect hardware and source. Evaluate callable `@spaces.GPU` durations for actual inputs. Reserve **sum of declared maximum seconds × size multiplier × (1 + allowed retries)** over every invocation, stage, warmup and repeat. Use the declared default (historically 60 s), not predicted runtime. Leave realistic margin; never underdeclare to gain admission. Prefer `large` when sufficient.
3. Check per-call tier limits, aggregate simultaneous allocations, remaining executions when supplied and the full effective-seconds budget. Unknown duration or aggregate cost blocks execution. `illegal duration` needs a valid smaller bound, not a reset. A scheduler rejection despite sufficient balance or a tier mismatch requires the read-only contradiction check.

Example at 1× `large` and 2× `xlarge`: a 90 s one-shot large reserves 90 s. One retry on xlarge reserves 360 s. With 359 s, block included-only work even if the predicted runtime is 10 s or the account has dollar credits.
