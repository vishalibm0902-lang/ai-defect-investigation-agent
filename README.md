# AI Defect Investigation Agent

A beginner-friendly Python project for modelling software defects, log evidence, and investigations. The current implementation focuses on the Day 4 object-oriented programming assignment; it does not yet connect to external systems or AI services.

## Current Features

- Create `Defect` objects with an ID, description, severity, and status.
- Validate defect severity values: `CRITICAL`, `HIGH`, `MEDIUM`, and `LOW`.
- Default each new defect to the `OPEN` status.
- Update a defect's status with `update_status()`.
- Create independent `LogEntry` objects.
- Collect multiple log entries as evidence for an `Investigation`.
- Keep evidence isolated between separate investigations.
- Generate JSON-serializable investigation summaries.
- Run unit tests using Python's built-in `unittest` framework.

## Project Structure

```text
ai-defect-investigation-agent/
├── backend/
│   ├── main.py                   # Synthetic demonstration workflow
│   ├── models/
│   │   ├── __init__.py           # Public model imports
│   │   ├── defect.py             # Defect model and severity validation
│   │   ├── log_entry.py          # Log evidence model
│   │   └── investigation.py      # Defect and evidence composition
│   └── tests/
│       └── test_models.py        # Unit tests for all model classes
├── frontend/                     # Placeholder for future work
├── sample_data/                  # Placeholder for future work
├── reports/                      # Placeholder for future work
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later

The current Day 4 implementation only uses the Python standard library, so no package installation is required.

## Run the Demonstration

From the project root, run:

```powershell
python -m backend.main
```

The demonstration creates two independent defects and investigations, adds separate log evidence to each, updates one defect status, and prints formatted JSON summaries.

## Run the Tests

From the project root, run:

```powershell
python -m unittest discover -s backend/tests -v
```

The test suite verifies:

- Valid and invalid severity handling.
- Default and updated defect statuses.
- Independent `Defect` and `LogEntry` objects.
- Empty, single, and multiple evidence entries.
- Evidence isolation across investigations.
- JSON serialization of investigation summaries.

## Example Usage

```python
from backend.models import Defect, Investigation, LogEntry


defect = Defect(
    defect_id="AST-1992",
    description="Shipment API returns an empty response.",
    severity="HIGH",
)

investigation = Investigation(defect)
investigation.add_evidence(
    LogEntry(
        timestamp="2026-12-10 10:30:00",
        error_message="NullPointerException in shipment response mapper.",
        source="shipment-service",
        log_level="ERROR",
    )
)

defect.update_status("IN_PROGRESS")
print(investigation.summarize())
```

Example summary shape:

```json
{
  "defect": {
    "defect_id": "AST-1992",
    "description": "Shipment API returns an empty response.",
    "severity": "HIGH",
    "status": "IN_PROGRESS"
  },
  "evidence": [
    {
      "timestamp": "2026-12-10 10:30:00",
      "error_message": "NullPointerException in shipment response mapper.",
      "source": "shipment-service",
      "log_level": "ERROR"
    }
  ]
}
```

## OOP Design

- **Classes and objects:** `Defect`, `LogEntry`, and `Investigation` model the core domain data.
- **Constructors and instance attributes:** Each object initializes and owns its own data.
- **Class variables:** `Defect` defines allowed severities and a default status.
- **Object composition:** An `Investigation` contains one `Defect` and a list of `LogEntry` objects.
- **Validation:** Defect severity is validated during initialization.
- **Type hints and docstrings:** All public model methods document expected inputs and return values.
- **Modules and packages:** Models are exposed through `backend.models`.

## Current Limitations

The following are intentionally out of scope for the current learning assignment:

- AI, LLM, RAG, or vector database integration.
- JIRA, Git, log-platform, or database integration.
- HTTP APIs, FastAPI endpoints, and frontend implementation.
- Docker/runtime deployment configuration.
- Persistent storage and authentication.

These capabilities can be added in later stages without changing the current core models.
