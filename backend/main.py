from models.defect import Defect
from models.log_entry import LogEntry
from models.investigation import Investigation
import json

def main():

    defect = Defect(
        "AST-1992",
        "Api returns empty response",
        "Highest"
    )


    log = LogEntry(
        "2026-12-10 10:30:00",
        "NullPointerException",
        "shipment-service",
        "ERROR"
    )

    investigation = Investigation(defect)
    investigation.add_evidence(log)
    json.dumps(investigation.summarize(),default=vars,indent=2)

    print(json.dumps(investigation.summarize(),default=vars,indent=2))


if __name__ == "__main__":
    main()
