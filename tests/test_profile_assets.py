from pathlib import Path
import unittest


class ProfileAssetTests(unittest.TestCase):
    def test_profile_documents_and_local_assets_exist(self):
        root = Path(__file__).parents[1]
        for readme in (root / "README.md", root / "README-pt.md", root / "README-es.md"):
            self.assertTrue(readme.is_file())
        self.assertGreaterEqual(len(list((root / "assets" / "readme").glob("*.svg"))), 10)


if __name__ == "__main__":
    unittest.main()
