
from .defect import Defect
from .log_entry import LogEntry


class Investigation:

    def __init__(self, defect: Defect):
        self.defect = defect
        self.log_entry = []

    def add_evidence(self, log_entry: LogEntry):
        self.log_entry.append(log_entry)

    def get_evidence(self):
        return {
            "log_entry": self.log_entry
        }

    def update_evidence(self) -> LogEntry | None:
       for item in self.log_entry:
           if(item.log_level == "ERROR"):
             item.log_level = "NO ERROR"
             return item

    def summarize(self):
        return {
            "log_entry": self.log_entry,
            "defect": self.defect
        }
