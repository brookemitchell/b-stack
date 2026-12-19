# Qualify a disposable Exe.dev VM

Read the [HTTPS API](https://exe.dev/docs/https-api), [CLI reference](https://exe.dev/docs/section/11-cli-reference), and [integration selectors](https://exe.dev/docs/cli-integrations) for current provider behavior.

## Check permissions and isolation first

- Use filtered inventory to verify the exact target is absent. Inventory may contain bearer links or account data, so report only counts and target presence. Treat unknown inventory as a stop condition.
- Check for inherited integrations. Personal `auto:all` selectors cover future VMs, even when a VM has no tags. Detaching `vm:NAME` does not cancel a separate `auto:all` grant. Prefer an isolated account and confirm it has no inherited attachments. Changing existing integration selectors requires separate authorization.
- Have the owner issue a short-lived credential in a trusted terminal. Prefer a separate token restricted to `ssh <vm-name>` for guest commands. Do not assume the provider scopes `new`, `restart`, or `rm` to one VM; enforce the exact target locally and use a dedicated account to limit impact. Never put credentials or raw responses in a transcript.

From the skill directory, run the read-only preflight with the proposed name:

```sh
python3 scripts/exe_preflight.py preflight --target example-probe-dev
```

Require exit zero, target absence, integration isolation, and all help checks authorized. Stop on unknown or denied checks. Help authorization does not prove a lifecycle action will succeed or that the guest meets requirements.

## Run and clean up the probe

Record the approved VM name, resource limits, image, cost bound, and teardown deadline. Confirm the exact target is still absent before creating it. Avoid secrets, integrations, public shares, and custom domains. Confirm isolation again before guest checks.

Test only the capabilities the workload needs. Verify command exit status independently: HTTP 200 alone does not prove guest success, and Python urllib does not expose `X-Exe-Exit` as an ordinary response header. If testing transfer and persistence, round-trip a non-secret canary and compare its bytes before and after restart. Verify an independent recovery path before changing host network rules.

Delete only the exact VM created for the probe and verify absence with fresh filtered inventory. A timeout leaves the action's result unknown; inspect state before retrying. Never mutate a pre-existing VM that happens to have the same name.
