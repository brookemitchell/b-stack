---
name: irrefutable-proof
description: "Tests falsifiable claims when asked for irrefutable proof, before/after evidence, end-to-end verification, deployment confirmation or regression coverage. Not a visual explainer."
---

# Irrefutable proof

**What would look different if the claim were false?** Load `proving-changes` when available and run one combined campaign.

1. **Freeze the cases.** State claim, environment, acceptance condition and refuting observation. Cover the reported inputs, boundaries, failure and recovery, a nearby unchanged control and at-risk callers. Explain any later expectation change.
2. **Establish before.** Reproduce the failure, record pre-feature behavior or capture equivalent refactor outputs and effects. Use an isolated checkout or fixture, never reset or stash others’ work. Verify running build identities. Investigate missing baselines; after-only success cannot establish a fix.
3. **Replay after.** Keep data, config, timing and viewport identical. Exercise the actual changed branch through the strongest authorized user path. Prefer the real stack; label substitutes and skipped boundaries. A mock can’t validate the boundary it replaces.
4. **Cross-check.** Pair screenshots with DOM or persisted state, API responses with stored results, or outputs with independent invariants. For a regression test or harness, confirm it detects the broken version or a safe isolated fault, then restore the copy. Another model’s agreement isn’t measurement.

Match evidence to the claim:

- Packaging: run the shipping artifact. Deployment: observe both the deployed version and new path executing.
- Race: force the same interleaving on both builds. Performance: repeat comparable workloads; report units, sample size and distribution. Nondeterminism: fresh trials, realistic held-out cases, negative controls, counts and variation.

Inspect captures and rerun invalid ones. Disclose flakes, discarded runs and contradictions. Run relevant lint, type and build checks. Review the diff for weakened assertions, test-only shortcuts, secrets and unrelated changes. Keep sanitized evidence in the designated artifact location.

Proof alone never authorizes delivery, paid resources, real messages, shared writes or production faults. Protect private data. Clean up only authorized disposable resources you created.

Lead with the result and exact scope. Give expected vs actual before → after, commands, exit status, output, inspected artifacts, versions and rerun steps. Name gaps, failures and delivery status. Never promise zero regressions.
