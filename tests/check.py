"""Run with Python 3.10+. Tests classified inputs, not natural language recognition."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rules = json.loads((root / "choose-model/references/priority.json").read_text())
cases = json.loads((root / "tests/scenarios.json").read_text())
order = ["critical", "advanced", "specialized", "standard", "economy"]


def route(tags):
    if not tags:
        return "inactive"
    tier = next((t for t in order if set(tags).intersection(rules[t])), "clarify")
    if "reasoning_failure" in tags:
        return {"economy": "standard", "standard": "advanced",
                "specialized": "advanced"}.get(tier, tier)
    return tier


for prompt, tags, expected in cases:
    actual = route(tags)
    if actual != expected:
        raise SystemExit(f"{prompt}: expected {expected}, got {actual}")
print(f"{len(cases)} classified routing cases passed")
