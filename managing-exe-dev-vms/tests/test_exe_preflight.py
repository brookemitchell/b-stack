import contextlib
import importlib.util
import io
import json
import pathlib
import unittest
import urllib.error
from unittest import mock

SPEC = importlib.util.spec_from_file_location(
    "exe_preflight", pathlib.Path(__file__).parents[1] / "scripts/exe_preflight.py")
client = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(client)
SECRET = "exe1.fake-credential https://example.invalid/bearer-secret"


class PreflightTests(unittest.TestCase):
    def test_inventory_never_copies_provider_values(self):
        result = client.project("inventory", {"vms": [
            {"vm_name": "probe", "share_links": [SECRET], "https_url": SECRET},
            {"vm_name": SECRET, "unexpected": SECRET}], "error": SECRET}, "probe")
        self.assertEqual(result, {"ok": True, "vm_count": 2, "target_present": True})
        self.assertNotIn(SECRET, json.dumps(result))

    def test_missing_or_malformed_inventory_is_not_absence(self):
        for value in ({}, [], {"vms": [None]}, {"vms": [{"name": "probe"}]}):
            self.assertFalse(client.project("inventory", value, "probe")["ok"])
        self.assertFalse(client.project("inventory", {"vms": []}, "probe")["target_present"])

    def test_selectors_and_unknowns_fail_isolation_closed(self):
        for selector in ("auto:all", "vm:probe", SECRET, "auto:future"):
            result = client.project("integrations", [{"attachments": [selector], "secret": SECRET}], "probe")
            self.assertFalse(result["untagged_target_isolated"])
            self.assertNotIn(SECRET, json.dumps(result))
        result = client.project("integrations", [{"attachments": ["vm:other", "tag:prod"]}], "probe")
        self.assertTrue(result["untagged_target_isolated"])
        self.assertEqual(result["tag_selector_count"], 1)

    def test_attachment_schema_drift_never_reports_zero(self):
        for value in ({}, [{}], [{"attachments": "auto:all"}], [{"attachments": [{}]}]):
            self.assertFalse(client.project("integrations", value, "probe")["ok"])

    def test_http_errors_and_transport_exceptions_do_not_escape(self):
        for error in (
            urllib.error.HTTPError(SECRET, 403, SECRET, {}, io.BytesIO(SECRET.encode())),
            RuntimeError(SECRET), urllib.error.URLError(SECRET), TimeoutError(SECRET),
        ):
            with mock.patch.object(client.urllib.request, "build_opener") as build:
                build.return_value.open.side_effect = error
                result = client.fetch("ls -l", "inventory", "probe", "fake-token")
            self.assertFalse(result["ok"])
            self.assertNotIn(SECRET, json.dumps(result))

    def test_invalid_and_oversized_body_fail_closed(self):
        for body in (SECRET.encode(), b"x" * (client.LIMIT + 1), b'{"vms":null}'):
            with mock.patch.object(client.urllib.request, "build_opener") as build:
                response = build.return_value.open.return_value.__enter__.return_value
                response.status = 200
                response.read.return_value = body
                result = client.fetch("ls -l", "inventory", "probe", "fake-token")
                response.read.assert_called_once_with(client.LIMIT + 1)
            self.assertFalse(result["ok"])
            self.assertNotIn(SECRET, json.dumps(result))

    def test_redirect_refused(self):
        self.assertIsNone(client.NoRedirect().redirect_request(None, None, 302, SECRET, {}, SECRET))

    def test_cli_does_not_echo_bad_arguments(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            status = client.main([SECRET])
        self.assertEqual(status, 1)
        self.assertNotIn(SECRET, output.getvalue())

    def test_preflight_cannot_pass_with_denial_or_existing_target(self):
        def response(command, kind, target, token):
            if kind == "inventory":
                return {"ok": True, "target_present": False}
            if kind == "integrations":
                return {"ok": True, "untagged_target_isolated": True}
            return {"ok": True}
        with mock.patch.object(client, "fetch", side_effect=response):
            result = client.preflight("probe", "exe1.fake")
            self.assertTrue(result["preflight_passed"])
            self.assertFalse(result["runtime_qualified"])
        for blocked in ("rm --help", "ssh probe --help", "ls -l", "integrations list"):
            def deny(command, kind, target, token):
                return client.failure("command_denied", 403) if command == blocked else response(command, kind, target, token)
            with mock.patch.object(client, "fetch", side_effect=deny):
                self.assertFalse(client.preflight("probe", "exe1.fake")["preflight_passed"])
        for field, value in (("target_present", True), ("untagged_target_isolated", False)):
            def unsafe(command, kind, target, token):
                result = response(command, kind, target, token)
                if field in result:
                    result[field] = value
                return result
            with mock.patch.object(client, "fetch", side_effect=unsafe):
                self.assertFalse(client.preflight("probe", "exe1.fake")["preflight_passed"])


if __name__ == "__main__":
    unittest.main()
