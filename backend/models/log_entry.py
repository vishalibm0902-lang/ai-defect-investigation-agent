class LogEntry:

    def __init__(self,timestamp,error_message, source, log_level):
        self.timestamp = timestamp
        self.error_message = error_message
        self.source = source
        self.log_level = log_level

    def get_details(self):
        return {
            "timestamp": self.timestamp,
            "error_message": self.error_message,
            "source": self.source,
            "log_level": self.log_level
        }