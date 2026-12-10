"""Domain model for a defect investigation and its evidence."""

from .defect import Defect
from .log_entry import LogEntry


class Investigation:
    """Combines one defect with the log evidence collected for it."""

    def __init__(self, defect: Defect) -> None:
        """Create an investigation with no evidence entries."""
        self.defect: Defect = defect
        self.evidence: list[LogEntry] = []

    def add_evidence(self, log_entry: LogEntry) -> None:
        """Add one log entry to this investigation's evidence."""
        self.evidence.append(log_entry)

    def get_evidence(self) -> list[dict[str, str]]:
        """Return every evidence entry in dictionary format."""
        return [log_entry.get_details() for log_entry in self.evidence]

    def summarize(self) -> dict[str, object]:
        """Return a JSON-serializable summary of the defect and its evidence."""
        return {
            "defect": self.defect.get_details(),
            "evidence": self.get_evidence(),
        }
