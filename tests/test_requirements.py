"""
Requirement Pinning Tests — Rural Healthcare AI Navigation System
=================================================================
Verifies that requirements.txt declares exact versions for reproducible installs.
"""

import unittest
from pathlib import Path

REQUIREMENTS_FILE = Path(__file__).parent.parent / "requirements.txt"


class TestRequirementsPinned(unittest.TestCase):
    """Ensure every active requirement is pinned to an exact version."""

    def test_all_requirements_pinned(self):
        lines = [
            line.strip()
            for line in REQUIREMENTS_FILE.read_text(encoding="utf-8").splitlines()
            if line.strip()
            and not line.strip().startswith("#")
            and not line.strip().startswith("-r ")
        ]
        self.assertTrue(lines, "requirements.txt has no active requirements")
        for line in lines:
            with self.subTest(requirement=line):
                self.assertIn("==", line, f"Requirement is not pinned: {line}")


if __name__ == "__main__":
    unittest.main()
