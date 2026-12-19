#!/usr/bin/env python3
"""Policy-enforcing Exe.dev HTTPS API client."""

from __future__ import annotations

import argparse
import json
import os
import shlex
import sys
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass

ENDPOINT = "https://exe.dev/exec"
MAX_BODY = 64 * 1024
ALLOWED = {
    "whoami", "ls", "stat", "new", "restart", "rename", "resize", "tag",
    "comment", "cp", "rm", "ssh", "share", "domain", "integrations", "int",
}
EXCLUDED = {"billing", "team", "ssh-key", "grant-support-root"}
SENSITIVE_SCOPES = {"share", "domain", "integrations", "int"}
GATED_TOP_LEVEL = {"new", "restart", "rename", "resize", "cp", "rm", "ssh"}
FREE_INTEGRATION_QUERIES = {"list", "catalog"}
READ_ONLY_SUBCOMMANDS = {
    "share": {"show"},
    "domain": {"ls"},
    "integrations": {"list", "test", "catalog"},
    "int": {"list", "test", "catalog"},
}
BLOCKED_SECRET_FLAGS = {
    "--registry-auth", "--bearer", "--header", "--webhook-url",
}


class PolicyError(ValueError):
    pass


@dataclass(frozen=True)
class Plan:
    command: str
    classification: str
    confirmation_required: bool
    sensitive_scope: bool


def emit(value: object, *, stream=sys.stdout) -> None:
    print(json.dumps(value, indent=2, sort_keys=True), file=stream)


def flag_name(arg: str) -> str:
    return arg.split("=", 1)[0]


def is_share_link_key(key: object) -> bool:
    normalized = "".join(char for char in str(key).lower() if char.isalnum())
    return "share" in normalized and "link" in normalized


def sanitize_ls_response(value: object) -> object:
    if isinstance(value, dict):
        return {
            key: sanitize_ls_response(item)
            for key, item in value.items()
            if not is_share_link_key(key)
        }
    if isinstance(value, list):
        return [sanitize_ls_response(item) for item in value]
    return value


def classify(parts: list[str], allow_sensitive_scope: bool) -> Plan:
    if not parts:
        raise PolicyError("No Exe.dev command supplied after '--'.")
    if any("\x00" in part or "\n" in part or "\r" in part for part in parts):
        raise PolicyError("Command arguments may not contain control characters.")

    top = parts[0]
    if top in EXCLUDED:
        raise PolicyError(f"'{top}' is excluded by this skill's safety policy.")
    if top not in ALLOWED:
        raise PolicyError(f"'{top}' is not in this skill's command allowlist.")

    blocked = sorted({flag_name(arg) for arg in parts if flag_name(arg) in BLOCKED_SECRET_FLAGS})
    if blocked:
        raise PolicyError(
            "Credential-valued flags are blocked over /exec (no stdin): " + ", ".join(blocked)
        )

    subcommand = parts[1] if len(parts) > 1 else ""
    sensitive = top in SENSITIVE_SCOPES
    free_integration_query = (
        top in {"integrations", "int"}
        and subcommand in FREE_INTEGRATION_QUERIES
    )
    if sensitive and not free_integration_query and not allow_sensitive_scope:
        raise PolicyError(
            f"'{top}' requires an explicit user request for that category and --allow-sensitive-scope."
        )

    gated = top in GATED_TOP_LEVEL
    if sensitive:
        gated = subcommand not in READ_ONLY_SUBCOMMANDS[top]

    if top in {"whoami", "ls", "stat"} or (sensitive and not gated):
        classification = "read"
    elif gated:
        classification = "high-impact"
    else:
        classification = "mutation"

    command = shlex.join(parts)
    if len(command.encode("utf-8")) > MAX_BODY:
        raise PolicyError("Command exceeds Exe.dev's 64 KiB request-body limit.")
    return Plan(command, classification, gated, sensitive)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Safely call Exe.dev's POST /exec API using EXE_DEV_API_TOKEN."
    )
    parser.add_argument("--plan", action="store_true", help="validate and print policy plan; no auth/network")
    parser.add_argument("--confirm", action="store_true", help="assert immediate user confirmation for a gated action")
    parser.add_argument(
        "--allow-sensitive-scope",
        action="store_true",
        help="assert that share/domain or an integration mutation was explicitly requested",
    )
    parser.add_argument("command", nargs=argparse.REMAINDER, help="command after --")
    args = parser.parse_args(argv)
    if args.command[:1] == ["--"]:
        args.command = args.command[1:]
    return args


def request(command: str, token: str, *, sanitize_ls: bool = False) -> object:
    req = urllib.request.Request(
        ENDPOINT,
        data=command.encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "text/plain; charset=utf-8",
            "Accept": "application/json, text/plain;q=0.9",
            "User-Agent": "amp-managing-exe-dev-vms/1",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=35) as response:
            body = response.read()
            status = response.status
    except urllib.error.HTTPError as exc:
        body = exc.read()
        text = body.decode("utf-8", errors="replace").strip()
        try:
            detail: object = json.loads(text)
            if sanitize_ls:
                detail = sanitize_ls_response(detail)
        except json.JSONDecodeError:
            detail = (
                "Non-JSON ls error response withheld."
                if sanitize_ls
                else text or exc.reason
            )
        raise RuntimeError(json.dumps({"ok": False, "status": exc.code, "error": detail})) from None
    except urllib.error.URLError as exc:
        raise RuntimeError(json.dumps({"ok": False, "error": "network_error", "detail": str(exc.reason)})) from None

    text = body.decode("utf-8", errors="replace")
    try:
        result = json.loads(text)
        return sanitize_ls_response(result) if sanitize_ls else result
    except json.JSONDecodeError:
        if sanitize_ls:
            return {
                "ok": False,
                "status": status,
                "error": "Non-JSON ls response withheld to avoid exposing share links.",
            }
        return {"ok": True, "status": status, "output": text}


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        plan = classify(args.command, args.allow_sensitive_scope)
        if args.plan:
            emit({"ok": True, "network": False, **asdict(plan)})
            return 0
        if plan.confirmation_required and not args.confirm:
            raise PolicyError(
                "This action requires explicit confirmation immediately before execution; rerun with --confirm only after it is received."
            )
        token = os.environ.get("EXE_DEV_API_TOKEN", "")
        if not token:
            raise PolicyError(
                "EXE_DEV_API_TOKEN is unavailable. Store it as a personal Amp secret and refresh orb processes."
            )
        emit(request(plan.command, token, sanitize_ls=args.command[0] == "ls"))
        return 0
    except PolicyError as exc:
        emit({"ok": False, "error": "policy_error", "detail": str(exc)}, stream=sys.stderr)
        return 2
    except RuntimeError as exc:
        try:
            emit(json.loads(str(exc)), stream=sys.stderr)
        except json.JSONDecodeError:
            emit({"ok": False, "error": "request_error", "detail": str(exc)}, stream=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
