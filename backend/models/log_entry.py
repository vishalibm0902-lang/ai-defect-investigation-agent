"""Domain model for a single log entry."""


class LogEntry:
    """Stores one log record associated with a defect investigation."""

    def __init__(
        self,
        timestamp: str,
        error_message: str,
        source: str,
        log_level: str,
    ) -> None:
        """Create a log entry from the supplied log details."""
        self.timestamp: str = timestamp
        self.error_message: str = error_message
        self.source: str = source
        self.log_level: str = log_level

    def get_details(self) -> dict[str, str]:
        """Return this log entry as a JSON-serializable dictionary."""
        return {
            "timestamp": self.timestamp,
            "error_message": self.error_message,
            "source": self.source,
            "log_level": self.log_level,
        }
