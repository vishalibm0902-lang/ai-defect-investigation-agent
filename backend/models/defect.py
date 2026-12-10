class Defect:
    VALID_SEVERITIES = ("CRITICAL", "HIGH", "MEDIUM", "LOW")
    def __init__(self, defect_id, description, severity):
        self.defect_id = defect_id
        self.description = description
        self.severity = severity

    def get_details(self):
        return {
            "defect_id": self.defect_id,
            "description": self.description,
            "severity": self.severity,
        }

    def update_status(self, status):
        pass

    def validate_severity(self):
        if self.severity not in self.VALID_SEVERITIES:
            raise ValueError(
                f"Invalid severity: {self.severity}"
            )
