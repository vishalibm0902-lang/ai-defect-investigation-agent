
from .defect import Defect
from .log_entry import LogEntry


class Investigation:

    def __init__(self, defect: Defect):
        self.defect = defect

    def add_evidence(self, log_entry: LogEntry):
        self.log_entry = log_entry

    def get_evidence(self):
        return {
            "log_entry": self.log_entry
        }

    def summarize(self):
        return {
            "log_entry": self.log_entry,
            "defect": self.defect
        }
