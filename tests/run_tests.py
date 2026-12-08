"""Run every scenario in tests/scenarios.json through the agent.

Writes one transcript per scenario to tests/transcripts/<id>.txt
and prints a pass or fail line for each one.

Run it from the repo root with: python3 tests/run_tests.py
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.agent import Agent

SCENARIOS_FILE = ROOT / "tests" / "scenarios.json"
TRANSCRIPTS_DIR = ROOT / "tests" / "transcripts"


def run_one(scenario):
    agent = Agent(
        customer_name=scenario["customer_name"],
        language=scenario["language"],
    )
    lines = []
    lines.append("Agent: %s" % agent.greeting())
    for turn in scenario["turns"]:
        lines.append("Customer: %s" % turn)
        reply = agent.process(turn)
        lines.append("Agent: %s" % reply)
        if agent.outcome is not None:
            break
    lines.append("")
    lines.append("Outcome: %s" % agent.outcome)
    lines.append("End reason: %s" % agent.end_reason)
    lines.append("Collected: %s" % agent.collected)
    return agent, lines


def main():
    scenarios = json.loads(SCENARIOS_FILE.read_text(encoding="utf-8"))["scenarios"]
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    passed = 0
    failed = 0
    for scenario in scenarios:
        agent, lines = run_one(scenario)
        out_file = TRANSCRIPTS_DIR / ("%s.txt" % scenario["id"])
        out_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        problems = []
        if agent.outcome != scenario["expected_outcome"]:
            problems.append(
                "outcome was %s, expected %s"
                % (agent.outcome, scenario["expected_outcome"])
            )
        for key, value in scenario.get("expected_collected", {}).items():
            if agent.collected.get(key) != value:
                problems.append(
                    "%s was %s, expected %s"
                    % (key, agent.collected.get(key), value)
                )
        if problems:
            failed += 1
            print("FAIL %s: %s" % (scenario["id"], "; ".join(problems)))
        else:
            passed += 1
            print("PASS %s: %s" % (scenario["id"], scenario["name"]))
    print("")
    print("%d passed, %d failed, %d total" % (passed, failed, len(scenarios)))
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
