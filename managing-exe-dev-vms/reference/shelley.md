# Optional Shelley execution route

Use Shelley for a bounded Exe.dev specialist task when it offers a concrete
advantage over direct execution. Do not delegate routine reads just to add an
agent, and do not assume an installed Shelley has Exe.dev management access.

## Discover and smoke-test locally

Inspect the installed interface rather than assuming flags or model names:

```bash
command -v shelley
shelley --help
shelley client chat -h
shelley client read -h
```

Missing CLI or an unreachable local server is a blocker for this route, not
permission to install software, start services, expose ports, or change accounts.

For an authorized connectivity test, ask Shelley to run only this local command:

```bash
python3 -c 'import os,socket,shutil,json; print(json.dumps({"hostname":socket.gethostname(),"exe_dev_api_token_present":bool(os.environ.get("EXE_DEV_API_TOKEN")),"exe_cli_available":shutil.which("exe") is not None}))'
```

State explicitly that it must not read credential files, print credential values,
change files, access unrelated conversations, or run remote commands. This checks
local execution and credential/tool **presence only**, not credential validity,
scope, provider authentication, target access, or application health. Even an available
`exe` CLI is not proof of a working management route.

## Brief and invoke

Before delegation, give Shelley:

- The intended outcome, exact VM name, and relevant non-secret observations.
- The exact allowed commands/actions and whether it is read-only or mutating.
- The authorization already granted, including exposure/cost/downtime and rollback
  boundaries. If authorization is missing, ask the user before dispatching the
  gated action. Stop for approval if Shelley proposes anything outside that scope.
- The safety contract from `SKILL.md`, including excluded operations, least
  privilege, secret handling, sensitive-category opt-in, and output allowlisting.
  Require the same policy-enforcing wrapper for provider commands; delegation
  must not substitute an unreviewed transport to avoid its gates.
- The required evidence: target identity, actual exit status, allowlisted results,
  before/after fields for changes, and any denied commands or unresolved checks.
- A direction to do only this task and stop, without further delegation.

Use a dedicated agent tool if it supports Shelley. Otherwise, when shell-based
Shelley invocation is permitted, the tested CLI pattern is:

```bash
shelley client chat -cwd /absolute/task/directory -disable-notifications \
  -p 'A bounded task containing no credentials or private payloads.'
```

Capture the returned `conversation_id` and follow **that exact conversation**;
do not start a replacement if a wait ends before completion. The chat command's
exit zero confirms submission, not completion of the delegated commands.
When continuing a conversation, identify the new request's sequence and require
tool results after it. In testing, an immediate `read -wait` could return the
previous completed turn before the new turn appeared; wait briefly and read the
same conversation again rather than resubmitting or accepting old evidence.

Use `shelley client read -wait -full CONVERSATION_ID` only inside a
capture-and-allowlist filter. Full records include tool payloads and conversation
metadata; never stream them wholesale into the Amp transcript or print captured
errors. Project only the requested safe tool results and actual exit codes, not
system prompts, hidden reasoning, credentials, share links, unrelated metadata,
or raw provider output. Without `-full`, message summaries may omit tool inputs
and results and cannot substantiate a success claim.

## Verify and report

Check the actual executed command and its result, not just Shelley's summary.
Independently inspect relevant postconditions when possible. Distinguish command
submission, local execution, provider authentication, target access, and the
requested service behavior. A hostname probe proves none of the later stages.
Do not infer application health from a VM listing or a static site's HTTP 200.

If credentials are absent or denied, report the blocker; do not ask Shelley to
retrieve another process's secrets, search credentials, or copy a token through
chat, prompts, command arguments, or logs. Use the approved Amp secret/private
input workflow. For runner injection, consult the current
[Amp runner environment documentation](https://ampcode.com/docs/cli/runners#secrets-env-vars)
and `reference/setup.md`. Do not restart the runner or broaden secret access
without authorization. Finish with what was actually verified, changes made, and
remaining limitations.
