# Exe.dev API and Amp secret setup

For disposable sandbox work, read [qualification.md](qualification.md) first.
It covers provider permissions and how to check integration isolation.
The opaque `exe1` credential cannot
be edited or decoded to extend its signed permissions. Generate a replacement
through an authorized owner interface; changing this skill does not grant access.

## 1. Create the narrowest Exe.dev token

Run token-generation commands in your own trusted terminal connected to Exe.dev. Never paste the resulting token into chat or source control.

Recommended read-only starting token (7-day expiry):

```bash
ssh exe.dev ssh-key generate-api-key \
  --label=amp-exe-read \
  --cmds=whoami,ls,stat \
  --exp=7d
```

If lifecycle management is required, create a separate short-lived token with only the required commands. This example intentionally omits deletion, sharing, domains, integrations, team, billing, SSH-key administration, and support-root access:

```bash
ssh exe.dev ssh-key generate-api-key \
  --label=amp-exe-lifecycle \
  --cmds=whoami,ls,stat,new,restart,rename,resize,tag,comment,cp \
  --exp=7d
```

Add a command only for the task that needs it. Exe.dev permissions treat subcommands separately: for example, `share show` does not grant every `share` operation. For remote execution, prefer a separate token restricted to one permitted VM:

```bash
ssh exe.dev ssh-key generate-api-key \
  --label=amp-exe-run-my-vm \
  --cmds="'ssh my-vm'" \
  --exp=1d
```

Use a similarly short-lived, separate token for `rm`, share/domain mutations, or integrations. Never grant billing, team administration, `ssh-key` management, or `grant-support-root` to this skill's token.

Exe.dev tokens default to effectively no expiry unless `--exp` is supplied. Always set an expiry. The API has no replay nonce, so short lifetimes reduce replay risk. Rotate by generating a replacement token, updating the Amp secret, refreshing orb processes, verifying `whoami`, and allowing the old token to expire. Use separate Exe.dev SSH keys for stronger revocability when appropriate.

## 2. Store it as a personal Amp secret

Store the credential exactly as the personal secret `EXE_DEV_API_TOKEN`. Enter it only in a trusted terminal; this command does not echo it:

```bash
read -rsp 'Exe.dev API token: ' EXE_DEV_API_TOKEN; echo
printf %s "$EXE_DEV_API_TOKEN" | \
  amp secrets set EXE_DEV_API_TOKEN --user --secret --data-file -
unset EXE_DEV_API_TOKEN
```

Confirm only that the secret name exists; secret values are never returned:

```bash
amp secrets list --user
```

For an already-running orb to receive a newly set or rotated secret, run:

```bash
amp orb restart-processes
```

Then verify the least-privilege identity path:

```bash
python3 scripts/exe_preflight.py preflight --target example-probe-dev
```

This emits filtered status only and exits nonzero when capabilities or isolation
are insufficient. Never print the legacy client's raw stdout/stderr.

## API behavior and troubleshooting

- Endpoint: `POST https://exe.dev/exec`; request body is the lobby command without `ssh exe.dev`.
- Authentication: `Authorization: Bearer ...`, sourced only from `EXE_DEV_API_TOKEN` by the wrapper.
- JSON is automatically enabled for lobby API responses.
- 400: malformed/empty command; 401: malformed or expired token; 403: command absent from token `cmds`; 404: unknown command; 413: over 64 KiB; 422: command failed; 429: per-key rate limit; 504: exceeded 30 seconds.
- There is no stdin or PTY. Command output from VM execution combines stdout and stderr.

Official sources: [HTTPS API](https://exe.dev/docs/https-api), [run commands on a VM](https://exe.dev/docs/https-api-run-on-vm), [SSH key/token CLI](https://exe.dev/docs/cli-ssh-key), and [CLI reference](https://exe.dev/docs/section/11-cli-reference).
