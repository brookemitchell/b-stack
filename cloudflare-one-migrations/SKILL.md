---
name: cloudflare-one-migrations
description: Maps VPN, SWG, firewall and SASE policies to Cloudflare One and plans cutovers from Zscaler ZIA/ZPA, Palo Alto or Prisma. Not for routine Cloudflare One configuration.
---

# Migrate to Cloudflare One

Account for every source rule, including rules you cannot migrate. A plan is not approval to cut over.

1. Request structured exports and logs using the [vendor checklist and mapping traps](reference/vendors.md). Resolve object, group and service IDs across files. Preserve rule order, exceptions, disabled status and hit counts. Check vendor formats and current [Cloudflare One](https://developers.cloudflare.com/cloudflare-one/) schemas before generating config.
2. Produce a ledger: source rule → target objects or Not Migrated, confidence, missing prerequisites, parity gap, security impact, decision owner. Resolve identity, posture, source-IP, TLS and warning-action differences explicitly. Never silently widen scope. Require approval to remove stale rules or introduce even a temporary allow-all; time-limit any such exception.
3. Sequence identity/SCIM, connectivity and DNS, lists, TLS exceptions, reusable Access policies and apps, Gateway rules, DLP/CASB. Establish logging and rollback before enforcement. Prefix staged objects and keep them disabled or audit-only until gaps are reviewed.
4. Reconcile expected counts including splits after each stage. Stop on unexplained differences. Pilot a small group or site after re-authentication. Compare old and new allow/deny logs, private reachability, inspection and Do Not Inspect behavior before requesting expansion.

Name who can roll back, what triggers it and how to disable prefixed rules and restore routing or pilot membership. Keep source infrastructure available until decommissioning is approved.
