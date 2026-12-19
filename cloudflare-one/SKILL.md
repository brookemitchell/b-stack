---
name: cloudflare-one
description: Designs, configures and diagnoses Cloudflare One Zero Trust and SASE, including Access, Gateway, WARP, Tunnel, WAN and DLP. For vendor cutovers use cloudflare-one-migrations.
---

# Cloudflare One

Trace one user or service to one destination. Access authorizes an app; Gateway filters traffic. A healthy tunnel proves neither authorization nor origin reachability.

1. Identify the account, client profile, identity, protocol, destination and failure time. Start with the Access decision, Gateway event or device diagnostics, then inspect the matched policy, route and DNS answer. Without account access, name the missing evidence and next test.
2. Read the relevant section of [controls and checks](reference/controls.md) for identity, device enrollment, routing, inspection, CASB, infrastructure, logs or WAN. Verify IDs, selectors, precedence and bodies against account objects and the current [docs](https://developers.cloudflare.com/cloudflare-one/) and API schema.
3. Create reusable Access policies before attaching them. Verify exact IdP claims after sync and re-authentication; Gateway groups are not Access Groups. For private apps check the on-ramp, split tunnel, resolver, route, connector and origin. For TLS/DLP deploy trust and pinned-app exceptions before inspection.
4. State prerequisites, affected users, rollback and pilot scope. Stage disabled or audit-only. Require explicit approval for broad production enforcement. Capture one-time credentials directly in the approved secret store.

Test both allowed and denied traffic from pilot devices, including failed posture or bypass cases. Match the observed rule in logs and check unaffected users before expanding.
