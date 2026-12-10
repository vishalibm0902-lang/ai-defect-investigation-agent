from models.defect import Defect
from models.log_entry import LogEntry
from models.investigation import Investigation
import json

def main():

    defect = Defect(
        "AST-1992",
        "Api returns empty response",
        "HIGH",
        "Open"
    )


    log1 = LogEntry(
        "2026-12-10 10:30:00",
        "NullPointerException",
        "shipment-service",
        "ERROR"
    )

    log2 = LogEntry(
        "2026-12-10 10:30:00",
        "NullPointerException",
        "shipment-service",
        "ERROR"
    )

    defect.update_status("Fixed")

    investigation = Investigation(defect)
    investigation.add_evidence(log1)
    investigation.add_evidence(log2)
    investigation.update_evidence()

    json.dumps(investigation.summarize(),default=vars,indent=2)

    print(json.dumps(investigation.update_evidence(),default=vars,indent=2))

    # print(json.dumps(investigation.summarize(),default=vars,indent=2))

    # print("Status->",defect.get_details())


if __name__ == "__main__":
    main()
