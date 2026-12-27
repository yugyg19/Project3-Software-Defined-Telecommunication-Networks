import json
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results/kpm_processed.json"
OUTPUT = ROOT / "results/edge_ai_analysis.json"

if not SOURCE.exists():
    print("No processed KPM data available. Run the KPM monitor first.")
    sys.exit(1)

data = json.loads(SOURCE.read_text())
records = data.get("measurements", [])

if not records:
    print("No measurements available for Edge-AI analysis.")
    sys.exit(0)

numeric_keys = ("PRB_usage_DL", "PRB_usage_UL", "DRB_UEThpDl", "DRB_UEThpUl")
analysis = []

for row in records:
    metrics = {}
    for key in numeric_keys:
        if key in row and isinstance(row[key], (int, float)):
            metrics[key] = row[key]

    if not metrics:
        continue

    high_load = any(
        key in metrics and metrics[key] >= 80
        for key in ("PRB_usage_DL", "PRB_usage_UL")
    )

    analysis.append({
        "metrics": metrics,
        "condition": "HIGH_LOAD" if high_load else "NORMAL_OR_UNCLASSIFIED",
        "method": "Rule-based threshold analysis"
    })

result = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "input_records": len(records),
    "analysed_records": len(analysis),
    "analysis": analysis
}

OUTPUT.write_text(json.dumps(result, indent=2))
print(f"Analysed {len(analysis)} records.")
print(f"Saved: {OUTPUT}")
