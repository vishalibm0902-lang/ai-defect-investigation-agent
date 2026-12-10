"""Domain model for a reported software defect."""

from typing import ClassVar


class Defect:
    """Represents a defect that is being investigated."""

    ALLOWED_SEVERITIES: ClassVar[tuple[str, ...]] = (
        "CRITICAL",
        "HIGH",
        "MEDIUM",
        "LOW",
    )
    DEFAULT_STATUS: ClassVar[str] = "OPEN"

    def __init__(
        self,
        defect_id: str,
        description: str,
        severity: str,
        status: str = DEFAULT_STATUS,
    ) -> None:
        """Create a defect and validate its severity."""
        self.defect_id: str = defect_id
        self.description: str = description
        self.severity: str = severity
        self.status: str = status
        self.validate_severity()

    def validate_severity(self) -> None:
        """Raise ValueError when severity is not one of the allowed values."""
        if self.severity not in self.ALLOWED_SEVERITIES:
            allowed_values = ", ".join(self.ALLOWED_SEVERITIES)
            raise ValueError(
                f"Invalid severity '{self.severity}'. "
                f"Allowed values are: {allowed_values}."
            )

    def update_status(self, status: str) -> None:
        """Update the current status of this defect."""
        self.status = status

    def get_details(self) -> dict[str, str]:
        """Return this defect as a JSON-serializable dictionary."""
        return {
            "defect_id": self.defect_id,
            "description": self.description,
            "severity": self.severity,
            "status": self.status,
        }
