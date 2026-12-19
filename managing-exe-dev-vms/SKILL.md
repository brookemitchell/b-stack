---
name: managing-exe-dev-vms
description: "Inspects and manages named Exe.dev VMs. Use for provisioning, troubleshooting, lifecycle changes, remote commands, sharing, domains or integrations on Exe.dev."
compatibility: HTTPS requires Python 3, access to https://exe.dev and EXE_DEV_API_TOKEN. Optional Shelley requires its CLI and a reachable local server.
---

# Manage Exe.dev VMs

**Start read-only on the user’s named target.** Prefer direct checks. Read [reference/setup.md](reference/setup.md) for scoped tokens and rotation. Use `EXE_DEV_API_TOKEN` from the environment only. Never put credentials in prompts, source, command bodies, setup scripts, `--env`, registry or integration flags.

From the skill directory run `python3 scripts/exe_preflight.py inventory --target NAME` for existing VMs, `integrations` instead of `inventory` for attachment checks, or `preflight` for a proposed VM. This typed diagnostic refuses redirects. Full preflight expects an absent, isolated, untagged target; nonzero means it failed. Passing isn’t runtime qualification.

Before provisioning read [reference/qualification.md](reference/qualification.md). No probe until deletion permission and integration isolation are resolved. Review tag attachments separately. Use stable lowercase `<project>-<purpose>-<environment>` names, smallest adequate explicit resources, project/environment/owner tags after review, and a purpose and review date for temporary VMs. Avoid production tags by default.

## Authorize the exact action

Use only the documented wrapper allowlist. Leave billing, team administration, SSH keys and `grant-support-root` to the user.

- `whoami`, `ls`, `stat`, `integrations list` and `integrations catalog` are reads. `tag` and `comment` are mutations.
- `share`, `domain` and `integrations`/`int` beyond those free queries require explicit category request and `--allow-sensitive-scope`, even for reads and connection tests. Gate all mutations in those categories. Prefer private, narrow, time-limited `vm:<name>` attachments (`--for`/`--until`). Public links, root, wildcards, `tag:` and `auto:all` need explicit scope.
- Also gate `rm` (destructive deletion), `new`/`cp` (cost), `restart` (downtime), `rename` (endpoint change), every `resize` (compare resources, cost increase and irreversible disk growth) and every `ssh` command. For SSH show the exact command and use a token restricted to `ssh <vm-name>`.

Before each gated action, show target, effect, cost, exposure, downtime and rollback limits. Carry forward explicit authorization only within its exact scope. Otherwise ask and wait. `--confirm` asserts authorization; it cannot grant permission or change token scopes.

## Execute and verify

`scripts/exe_dev.py` enforces policy, **not output safety**. Capture both streams privately and allowlist typed fields before any transcript, including metrics. Never print raw errors or responses, even after `ls` share-link filtering. Validate locally with `python3 scripts/exe_dev.py --plan -- COMMAND` (no network), then replace `--plan` with authorized flags for execution. Include sensitive scope on both calls when required.

HTTPS has no stdin or PTY, a 64 KiB request limit and 30-second timeout. No interactive or silently detached work. Require an explicit remote result protocol: HTTP 200 doesn’t prove exit zero (`X-Exe-Exit` is a trailer). Report current state before mutation, then outcome and verified changed fields only. Check changing syntax via filtered help, [HTTPS API](https://exe.dev/docs/https-api) or [CLI reference](https://exe.dev/docs/section/11-cli-reference).

Consider Shelley only for a concrete VM-local advantage and permitted delegation. Read [reference/shelley.md](reference/shelley.md) first. Use a dedicated agent tool when available, never the Amp CLI to launch agents. Bound target and actions, retain all gates and filtering, and verify evidence independently. Local success doesn’t establish remote access.
