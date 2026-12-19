import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import update  # noqa: E402


class BuildAppTest(unittest.TestCase):
    def test_build_app_repeats_build_as_build_number(self):
        resolved = {"version": {"version": "1.0.0", "buildVersion": "446", "date": "2026-12-19",
                                "downloadURL": "https://example.com/app.ipa", "size": 1},
                    "appPermissions": {"entitlements": [], "privacy": {}}}
        app = update.build_app({"name": "Test", "bundleIdentifier": "com.example.test"}, resolved)
        self.assertEqual(app["versions"][0]["buildVersion"], "446")
        self.assertEqual(app["versions"][0]["buildNumber"], "446")
        self.assertNotIn("buildNumber", resolved["version"])


if __name__ == "__main__":
    unittest.main()
