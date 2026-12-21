import unittest
from pathlib import Path


class StaticTest(unittest.TestCase):
    def test_readme_lists_existing_files(self):
        readme = Path("README.md").read_text(encoding="utf-8")
        for line in readme.splitlines():
            stripped = line.strip().split()[0] if line.strip() else ""
            if stripped.endswith((".md", ".json", ".py")) and "/" in stripped:
                self.assertTrue(Path(stripped).exists(), stripped)


if __name__ == "__main__":
    unittest.main()
