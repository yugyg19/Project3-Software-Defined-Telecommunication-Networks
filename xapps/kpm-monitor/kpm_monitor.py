import csv
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/kpm/kpm_measurements.csv"
OUTPUT = ROOT / "results/kpm_processed.json"

if not SOURCE.exists():
    print(f"No KPM measurement file found: {SOURCE}")
    print("The monitor is ready. Supply actual KPM measurements as CSV.")
    sys.exit(0)

records = []
with SOURCE.open(newline="") as f:
    for row in csv.DictReader(f):
        record = {}
        for key, value in row.items():
            try:
                record[key] = float(value)
            except (ValueError, TypeError):
                record[key] = value
        records.append(record)

result = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "source": str(SOURCE),
    "measurement_count": len(records),
    "measurements": records
}

OUTPUT.write_text(json.dumps(result, indent=2))
print(f"Processed {len(records)} actual KPM records.")
print(f"Saved: {OUTPUT}")
