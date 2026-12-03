import json
from pathlib import Path
from datetime import datetime, timezone

MEMORY_FILE = Path("nclm_memory.json")


def save_observation(label):
    if MEMORY_FILE.exists():
        records = json.loads(MEMORY_FILE.read_text())
    else:
        records = []

    record = {
        "label": label,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    records.append(record)

    MEMORY_FILE.write_text(
        json.dumps(records, indent=4)
    )


def read_memory():
    if not MEMORY_FILE.exists():
        return []

    return json.loads(MEMORY_FILE.read_text())
