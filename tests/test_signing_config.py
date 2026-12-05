import os
import secrets
import subprocess
import sys
import unittest


class SigningConfigTest(unittest.TestCase):
    def run_config(self, value=None, mode=None, expression="import app.config"):
        env = os.environ.copy()
        env.pop("SECRET_KEY", None)
        env.pop("APP_ENV", None)
        env["PYTHON_DOTENV_DISABLED"] = "1"
        if value is not None:
            env["SECRET_KEY"] = value
        if mode is not None:
            env["APP_ENV"] = mode
        return subprocess.run(
            [sys.executable, "-c", expression], env=env, capture_output=True, text=True, check=False
        )

    def test_default_mode_rejects_missing_key(self):
        result = self.run_config()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SECRET_KEY must be configured", result.stderr)

    def test_rejects_short_explicit_key(self):
        result = self.run_config(value="short", mode="development")
        self.assertNotEqual(result.returncode, 0)

    def test_local_mode_can_sign_and_read_a_token(self):
        result = self.run_config(
            mode="test",
            expression=(
                "from app.services.auth import create_access_token, decode_access_token; "
                "assert decode_access_token(create_access_token({'sub': 'tester'}))['sub'] == 'tester'"
            ),
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_production_accepts_an_explicit_key(self):
        result = self.run_config(value=secrets.token_urlsafe(64))
        self.assertEqual(result.returncode, 0, result.stderr)


    def test_self_registration_cannot_assign_admin_role(self):
        result = self.run_config(
            mode="test",
            expression=(
                "from unittest.mock import Mock\n"
                "from app.domain.enums import UserRole\n"
                "from app.services.auth import AuthService\n"
                "repo = Mock()\n"
                "try:\n"
                "    AuthService(repo).register('tester', 'tester@example.org', 'fixture-password', UserRole.ADMIN)\n"
                "except ValueError:\n"
                "    assert not repo.mock_calls\n"
                "else:\n"
                "    raise AssertionError('Admin roles cannot be assigned at registration')\n"
            ),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
