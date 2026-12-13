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

# Live state, matching fallback, expected decision
checks = [
    ("eligible", "yes", "live"),
    ("eligible", "no", "live"),
    ("empty", "yes", "blocked"),
    ("ineligible", "yes", "blocked"),
    ("partial", "yes", "pending"),
    ("partial", "no", "pending"),
    ("unavailable", "yes", "unverified"),
    ("unavailable", "no", "tier"),
    ("empty", "no", "blocked"),
    ("ineligible", "no", "blocked"),
]
policy = (root / "choose-model/references/discovery.md").read_text(encoding="utf-8")
rows = [tuple(part.strip() for part in line.strip("|").split("|")[:3])
        for line in policy.splitlines() if line.startswith("| ")][2:]
for state, fallback, expected in checks:
    decisions = [result for signal, match, result in rows
                 if signal == state and match in (fallback, "any")]
    if decisions != [expected]:
        raise SystemExit(f"{state}/{fallback}: expected {expected}, got {decisions}")
print(f"{len(checks)} discovery policy cases passed")
