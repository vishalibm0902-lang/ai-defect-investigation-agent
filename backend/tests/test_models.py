"""Unit tests for the Day 4 defect investigation models."""

import json
import unittest

from backend.models import Defect, Investigation, LogEntry


class DefectTests(unittest.TestCase):
    """Tests for Defect."""

    def test_valid_defect_uses_default_open_status(self) -> None:
        defect = Defect("DEF-1", "Example defect", "HIGH")

        self.assertEqual(defect.status, "OPEN")
        self.assertEqual(defect.severity, "HIGH")

    def test_invalid_severity_raises_value_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "Invalid severity 'HIGHEST'"):
            Defect("DEF-1", "Example defect", "HIGHEST")

    def test_update_status_changes_only_that_defect(self) -> None:
        first_defect = Defect("DEF-1", "First defect", "HIGH")
        second_defect = Defect("DEF-2", "Second defect", "LOW")

        first_defect.update_status("FIXED")

        self.assertEqual(first_defect.status, "FIXED")
        self.assertEqual(second_defect.status, "OPEN")

    def test_get_details_returns_all_attributes(self) -> None:
        defect = Defect("DEF-1", "Example defect", "CRITICAL", "IN_PROGRESS")

        self.assertEqual(
            defect.get_details(),
            {
                "defect_id": "DEF-1",
                "description": "Example defect",
                "severity": "CRITICAL",
                "status": "IN_PROGRESS",
            },
        )


class LogEntryTests(unittest.TestCase):
    """Tests for LogEntry."""

    def test_constructor_initializes_independent_attributes(self) -> None:
        first_log = LogEntry("2026-12-10 09:00:00", "First error", "api", "ERROR")
        second_log = LogEntry("2026-12-10 09:01:00", "Second error", "worker", "WARNING")

        self.assertEqual(first_log.error_message, "First error")
        self.assertEqual(second_log.source, "worker")
        self.assertNotEqual(first_log.get_details(), second_log.get_details())

    def test_get_details_returns_all_attributes(self) -> None:
        log_entry = LogEntry("2026-12-10 09:00:00", "Timeout", "api", "ERROR")

        self.assertEqual(
            log_entry.get_details(),
            {
                "timestamp": "2026-12-10 09:00:00",
                "error_message": "Timeout",
                "source": "api",
                "log_level": "ERROR",
            },
        )


class InvestigationTests(unittest.TestCase):
    """Tests for Investigation."""

    def setUp(self) -> None:
        self.defect = Defect("DEF-1", "Example defect", "HIGH")
        self.log_one = LogEntry("2026-12-10 09:00:00", "Timeout", "api", "ERROR")
        self.log_two = LogEntry("2026-12-10 09:02:00", "Retry failed", "api", "WARNING")

    def test_new_investigation_has_no_evidence(self) -> None:
        investigation = Investigation(self.defect)

        self.assertEqual(investigation.get_evidence(), [])

    def test_add_evidence_retains_single_entry(self) -> None:
        investigation = Investigation(self.defect)
        investigation.add_evidence(self.log_one)

        self.assertEqual(investigation.get_evidence(), [self.log_one.get_details()])

    def test_multiple_evidence_entries_are_not_overwritten(self) -> None:
        investigation = Investigation(self.defect)
        investigation.add_evidence(self.log_one)
        investigation.add_evidence(self.log_two)

        self.assertEqual(investigation.get_evidence(), [
            self.log_one.get_details(),
            self.log_two.get_details(),
        ])

    def test_summary_works_without_evidence(self) -> None:
        investigation = Investigation(self.defect)

        self.assertEqual(
            investigation.summarize(),
            {"defect": self.defect.get_details(), "evidence": []},
        )

    def test_summary_contains_defect_details_and_evidence(self) -> None:
        investigation = Investigation(self.defect)
        investigation.add_evidence(self.log_one)

        self.assertEqual(
            investigation.summarize(),
            {
                "defect": self.defect.get_details(),
                "evidence": [self.log_one.get_details()],
            },
        )

    def test_evidence_is_isolated_between_investigations(self) -> None:
        first_investigation = Investigation(self.defect)
        second_investigation = Investigation(Defect("DEF-2", "Other defect", "LOW"))
        first_investigation.add_evidence(self.log_one)

        self.assertEqual(len(first_investigation.get_evidence()), 1)
        self.assertEqual(second_investigation.get_evidence(), [])

    def test_summary_is_json_serializable(self) -> None:
        investigation = Investigation(self.defect)
        investigation.add_evidence(self.log_one)

        serialized_summary = json.dumps(investigation.summarize())

        self.assertIn('"defect_id": "DEF-1"', serialized_summary)


if __name__ == "__main__":
    unittest.main()
