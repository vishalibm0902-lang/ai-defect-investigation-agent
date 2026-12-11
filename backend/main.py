"""Run a synthetic demonstration of defect investigations."""

import json
import sys

from backend.models import Defect, Investigation, LogEntry
from backend.services import FileLoader


def main() -> None:
    """Create independent investigations and print their summaries."""
    fileLoader = FileLoader()
    try:
     data = fileLoader.extract_error_logs("sample_data/app.log")
     for line in data:
        if "ERROR" in line:
         print(line, end="")
     
     if data is None:
      raise ValueError("Logs data not found")
   #   else:
       #   print(data)
    
    except FileNotFoundError as e:
       print(f"Custom logs file not found : {e}",file=sys.stderr)
       raise
    except ValueError as e:
       print(f"Invalid Logs data: {e}",file=sys.stderr)
       raise
    
   #   data = fileLoader.extract_error_logs("sample_data/app.log")
   #       if data is None:
   #        raise ValueError("Defect data not found")
   #       else:
   #          print(data)
        
   #      except FileNotFoundError as e:
   #         print(f"Custom file not found : {e}",file=sys.stderr)
   #         raise
   #      except ValueError as e:
   #         print(f"Invalid Defect data: {e}",file=sys.stderr)
   #         raise
    
    # shipment_defect = Defect(
    #     defect_id="AST-1992",
    #     description="Shipment API returns an empty response.",
    #     severity="HIGH",
    # )
    # billing_defect = Defect(
    #     defect_id="BIL-104",
    #     description="Billing service rejects a valid payment request.",
    #     severity="CRITICAL",
    # )

    # shipment_investigation = Investigation(shipment_defect)
    # shipment_investigation.add_evidence(
    #     LogEntry(
    #         timestamp="2026-12-10 10:30:00",
    #         error_message="NullPointerException in shipment response mapper.",
    #         source="shipment-service",
    #         log_level="ERROR",
    #     )
    # )
    # shipment_investigation.add_evidence(
    #     LogEntry(
    #         timestamp="2026-12-10 10:32:00",
    #         error_message="Retry attempt returned an empty payload.",
    #         source="shipment-service",
    #         log_level="WARNING",
    #     )
    # )

    # billing_investigation = Investigation(billing_defect)
    # billing_investigation.add_evidence(
    #     LogEntry(
    #         timestamp="2026-12-10 11:00:00",
    #         error_message="Payment gateway returned HTTP 502.",
    #         source="billing-service",
    #         log_level="ERROR",
    #     )
    # )

    # shipment_defect.update_status("IN_PROGRESS")

    # print("Shipment investigation summary:")
    # print(json.dumps(shipment_investigation.summarize(), indent=2))
    # print("\nBilling investigation summary:")
    # print(json.dumps(billing_investigation.summarize(), indent=2))


if __name__ == "__main__":
    main()
