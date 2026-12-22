"""Tests for update_changelog_index.py.

Run with: python3 -m unittest scripts/test_update_changelog_index.py
"""

import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "update_changelog_index",
    Path(__file__).resolve().parent / "update_changelog_index.py",
)
index_script = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(index_script)


def security(urgency):
    return {"type": "security", "security": {"urgency": urgency}}


BREAKING = {"type": "breaking", "security": None}
FIX = {"type": "fix"}


class BuildReleaseRowTest(unittest.TestCase):
    def test_since_previous_flags_summarise_only_the_delta(self):
        row = index_script.build_release_row(
            {
                "version": "8.1.5-rc.15",
                "type": "rc",
                "date": "2026-12-22",
                "previous_version": "8.1.5-rc.14",
                "entries": [security("high"), BREAKING, security("low"), FIX],
                "since_previous": [security("low"), FIX],
            }
        )
        self.assertTrue(row["has_breaking"])
        self.assertEqual(row["max_security_urgency"], "high")
        self.assertEqual(row["previous_version"], "8.1.5-rc.14")
        self.assertFalse(row["since_previous_has_breaking"])
        self.assertTrue(row["since_previous_has_security"])
        self.assertEqual(row["since_previous_max_security_urgency"], "low")

    def test_delta_without_security_has_no_urgency(self):
        row = index_script.build_release_row(
            {
                "version": "8.1.5",
                "previous_version": "8.1.5-rc.15",
                "entries": [security("high")],
                "since_previous": [FIX],
            }
        )
        self.assertFalse(row["since_previous_has_security"])
        self.assertNotIn("since_previous_max_security_urgency", row)

    def test_release_without_since_previous_keeps_cumulative_row_only(self):
        row = index_script.build_release_row(
            {"version": "8.1.3", "entries": [security("moderate")]}
        )
        self.assertEqual(row["max_security_urgency"], "moderate")
        self.assertNotIn("previous_version", row)
        self.assertFalse(any(k.startswith("since_previous_") for k in row))


if __name__ == "__main__":
    unittest.main()
