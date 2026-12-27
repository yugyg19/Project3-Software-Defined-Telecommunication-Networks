import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "results/edge_ai_analysis.json"
OUTPUT = ROOT / "results/resource_recommendations.json"

if not SOURCE.exists():
    print("Run the Edge-AI analysis first.")
    raise SystemExit(1)

data = json.loads(SOURCE.read_text())
recommendations = []

for index, item in enumerate(data.get("analysis", []), start=1):
    if item["condition"] == "HIGH_LOAD":
        action = "Review PRB allocation and consider load balancing."
    else:
        action = "Continue monitoring; no resource change recommended."

    recommendations.append({
        "record": index,
        "condition": item["condition"],
        "recommendation": action,
        "execution": "DRY_RUN_ONLY"
    })

result = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "mode": "OBSERVE_ONLY",
    "control_actions_executed": 0,
    "recommendations": recommendations
}

OUTPUT.write_text(json.dumps(result, indent=2))
print(f"Generated {len(recommendations)} recommendations.")
print("Mode: OBSERVE_ONLY — no network control actions executed.")
print(f"Saved: {OUTPUT}")
