#!/usr/bin/env python3
"""Read-only qualification preflight. No provider strings cross the output boundary."""

import argparse
import datetime
import json
import os
import re
import shlex
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://exe.dev/exec"
LIMIT = 1024 * 1024
ERRORS = {400: "bad_request", 401: "invalid_token", 403: "command_denied",
          404: "unknown_command", 413: "request_too_large", 422: "command_failed",
          429: "rate_limited", 504: "timeout_outcome_unknown"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def failure(category, status=None):
    return {"ok": False, "error": category, "http_status": status}


def project(kind, value, target):
    """Allowlist shapes and derived booleans/counts; never copy provider strings."""
    if kind == "inventory":
        rows = value.get("vms") if isinstance(value, dict) else None
        if not isinstance(rows, list) or not all(
            isinstance(v, dict) and isinstance(v.get("vm_name"), str) for v in rows
        ):
            return failure("schema_mismatch")
        return {"ok": True, "vm_count": len(rows),
                "target_present": any(v["vm_name"] == target for v in rows)}
    if kind == "integrations":
        if not isinstance(value, list) or not all(
            isinstance(v, dict) and isinstance(v.get("attachments"), list)
            and all(isinstance(a, str) for a in v["attachments"]) for v in value
        ):
            return failure("schema_mismatch")
        selectors = [a for v in value for a in v["attachments"]]
        # Unknown selector formats (including future expiry encodings) block isolation.
        understood = all(a == "auto:all" or re.fullmatch(r"(?:vm|tag):[a-z0-9-]+", a)
                         for a in selectors)
        return {"ok": True, "integration_count": len(value),
                "auto_all_count": selectors.count("auto:all"),
                "target_direct_count": selectors.count("vm:" + target),
                "tag_selector_count": sum(a.startswith("tag:") for a in selectors),
                "selectors_understood": understood,
                "untagged_target_isolated": understood and "auto:all" not in selectors
                    and "vm:" + target not in selectors}
    if kind == "identity":
        return {"ok": True} if isinstance(value, dict) else failure("schema_mismatch")
    if kind == "help":
        return {"ok": True, "help_authorized_only": True} if isinstance(value, dict) else failure("schema_mismatch")
    return failure("unsupported_projection")


def fetch(command, kind, target, token):
    if not token:
        return failure("missing_credential")
    try:
        request = urllib.request.Request(
            ENDPOINT, data=command.encode(), method="POST",
            headers={"Authorization": "Bearer " + token, "Content-Type": "text/plain",
                     "Accept": "application/json"})
        # Never forward Authorization to a redirected host. Do not retry requests.
        with urllib.request.build_opener(NoRedirect).open(request, timeout=35) as response:
            status = response.status
            if status != 200:
                return failure("unexpected_http_status", status)
            body = response.read(LIMIT + 1)
        if len(body) > LIMIT:
            return failure("response_too_large", status)
        result = project(kind, json.loads(body), target)
        result["http_status"] = status
        return result
    except urllib.error.HTTPError as exc:
        # Do not read, log, stringify, or propagate exception bodies/headers/reasons.
        status = exc.code
        exc.close()
        return failure(ERRORS.get(status, "http_error"), status)
    except (ValueError, UnicodeError):
        return failure("invalid_response")
    except Exception:
        return failure("transport_or_internal_error")


def preflight(target, token):
    commands = {
        "identity": ("whoami", "identity"),
        "inventory": ("ls -l", "inventory"),
        "integrations": ("integrations list", "integrations"),
        "stat_help": ("stat --help", "help"),
        "new_help": ("new --help", "help"),
        "restart_help": ("restart --help", "help"),
        "delete_help": ("rm --help", "help"),
        "ssh_help": (shlex.join(["ssh", target, "--help"]), "help"),
    }
    checks = {name: fetch(command, kind, target, token)
              for name, (command, kind) in commands.items()}
    passed = all(c["ok"] for c in checks.values())
    isolated = checks["integrations"].get("untagged_target_isolated") is True
    absent = checks["inventory"].get("target_present") is False
    return {"ok": passed and isolated and absent, "checks": checks,
            "credential_format": "opaque_exe1" if token.startswith("exe1.") else "other",
            "credential_expiry_known": False,
            "preflight_passed": passed and isolated and absent,
            "runtime_qualified": False,
            "checked_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}


class SafeParser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError("invalid_arguments")


def main(argv=None):
    try:
        parser = SafeParser(description=__doc__)
        parser.add_argument("action", choices=("preflight", "inventory", "integrations"))
        parser.add_argument("--target", required=True)
        args = parser.parse_args(argv)
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", args.target):
            raise ValueError("invalid_target")
        token = os.environ.get("EXE_DEV_API_TOKEN", "")
        if args.action == "preflight":
            result = preflight(args.target, token)
        else:
            command = "ls -l" if args.action == "inventory" else "integrations list"
            result = fetch(command, args.action, args.target, token)
    except Exception:
        result = failure("invalid_arguments_or_internal_error")
    print(json.dumps(result, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
