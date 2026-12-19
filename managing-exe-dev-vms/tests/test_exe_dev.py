import importlib.util
import pathlib
import sys
import unittest
from unittest import mock

MODULE_PATH = pathlib.Path(__file__).parents[1] / "scripts" / "exe_dev.py"
SPEC = importlib.util.spec_from_file_location("exe_dev", MODULE_PATH)
exe_dev = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
sys.modules[SPEC.name] = exe_dev
SPEC.loader.exec_module(exe_dev)


class PolicyTests(unittest.TestCase):
    def test_read_is_allowed_without_confirmation(self):
        plan = exe_dev.classify(["stat", "prod-api", "--range=7d"], False)
        self.assertEqual(plan.classification, "read")
        self.assertFalse(plan.confirmation_required)

    def test_costly_creation_is_gated(self):
        plan = exe_dev.classify(["new", "--name=app-dev", "--cpu=4"], False)
        self.assertEqual(plan.classification, "high-impact")
        self.assertTrue(plan.confirmation_required)

    def test_excluded_command_is_rejected(self):
        with self.assertRaisesRegex(exe_dev.PolicyError, "excluded"):
            exe_dev.classify(["billing", "plan"], False)

    def test_sensitive_scope_requires_explicit_opt_in(self):
        with self.assertRaisesRegex(exe_dev.PolicyError, "explicit user request"):
            exe_dev.classify(["share", "show", "app-dev"], False)

    def test_sensitive_read_does_not_require_confirmation_after_opt_in(self):
        plan = exe_dev.classify(["domain", "ls", "app-dev"], True)
        self.assertEqual(plan.classification, "read")
        self.assertFalse(plan.confirmation_required)

    def test_integration_queries_do_not_require_scope_opt_in(self):
        for subcommand in ("list", "catalog"):
            with self.subTest(subcommand=subcommand):
                plan = exe_dev.classify(["integrations", subcommand], False)
                self.assertEqual(plan.classification, "read")
                self.assertFalse(plan.confirmation_required)

    def test_integration_test_still_requires_scope_opt_in(self):
        with self.assertRaisesRegex(exe_dev.PolicyError, "explicit user request"):
            exe_dev.classify(["integrations", "test", "github"], False)

    def test_integration_mutation_still_requires_scope_opt_in(self):
        with self.assertRaisesRegex(exe_dev.PolicyError, "explicit user request"):
            exe_dev.classify(["integrations", "attach", "github", "vm:app-dev"], False)

    def test_public_sharing_is_gated(self):
        plan = exe_dev.classify(["share", "set-public", "app-dev"], True)
        self.assertTrue(plan.confirmation_required)

    def test_vm_execution_is_gated_and_safely_quoted(self):
        plan = exe_dev.classify(["ssh", "app-dev", "printf '%s' hello"], False)
        self.assertTrue(plan.confirmation_required)
        self.assertIn("printf", plan.command)

    def test_credential_flags_are_blocked(self):
        with self.assertRaisesRegex(exe_dev.PolicyError, "Credential-valued"):
            exe_dev.classify(
                ["integrations", "add", "http-proxy", "--bearer=secret"], True
            )

    def test_control_characters_are_rejected(self):
        with self.assertRaisesRegex(exe_dev.PolicyError, "control"):
            exe_dev.classify(["comment", "app-dev", "bad\ncommand"], False)

    def test_ls_response_removes_share_link_fields_recursively(self):
        response = {
            "vms": [
                {
                    "vm_name": "app-dev",
                    "https_url": "https://app-dev.example.invalid",
                    "share_links": ["https://example.invalid/private"],
                    "metadata": {"shareLinks": ["token"], "status": "running"},
                }
            ],
            "Share Links": ["secret"],
        }

        sanitized = exe_dev.sanitize_ls_response(response)

        self.assertEqual(
            sanitized,
            {
                "vms": [
                    {
                        "vm_name": "app-dev",
                        "https_url": "https://app-dev.example.invalid",
                        "metadata": {"status": "running"},
                    }
                ]
            },
        )

    def test_ls_response_preserves_normal_https_url(self):
        response = {"vms": [{"https_url": "https://app-dev.example.invalid"}]}
        self.assertEqual(exe_dev.sanitize_ls_response(response), response)

    def test_ls_request_applies_sanitizer_before_returning(self):
        response = mock.MagicMock()
        response.__enter__.return_value = response
        response.status = 200
        response.read.return_value = (
            b'{"vms":[{"vm_name":"app-dev","share_links":["secret"]}]}'
        )

        with mock.patch.object(exe_dev.urllib.request, "urlopen", return_value=response):
            result = exe_dev.request("ls -l", "test-token", sanitize_ls=True)

        self.assertEqual(result, {"vms": [{"vm_name": "app-dev"}]})

    def test_non_json_ls_response_is_withheld(self):
        response = mock.MagicMock()
        response.__enter__.return_value = response
        response.status = 200
        response.read.return_value = b"Share Links: https://example.invalid/private"

        with mock.patch.object(exe_dev.urllib.request, "urlopen", return_value=response):
            result = exe_dev.request("ls -l", "test-token", sanitize_ls=True)

        self.assertFalse(result["ok"])
        self.assertNotIn("example.invalid", str(result))


if __name__ == "__main__":
    unittest.main()
