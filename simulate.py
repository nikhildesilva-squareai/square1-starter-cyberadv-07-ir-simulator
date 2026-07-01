#!/usr/bin/env python3
"""IR Simulator — entry point.

Usage:
    python simulate.py --scenario S1
    python simulate.py --scenario S2
    python simulate.py --scenario S3
"""

import argparse
import os

from irsim import load_scenario, triage_events, execute_playbook, generate_aar


def main() -> None:
    parser = argparse.ArgumentParser(description="Incident Response Simulator")
    parser.add_argument(
        "--scenario",
        required=True,
        choices=["S1", "S2", "S3"],
        help="Scenario ID to simulate",
    )
    parser.add_argument(
        "--data-dir",
        default=os.path.join(os.path.dirname(__file__), "..", "dataset"),
        help="Path to dataset directory",
    )
    parser.add_argument(
        "--output",
        default="aar_report.md",
        help="Output path for the After-Action Report",
    )
    args = parser.parse_args()

    scenarios_path = os.path.join(args.data_dir, "scenarios.json")
    events_path = os.path.join(args.data_dir, "event_stream.csv")

    # 1. Load scenario and events
    scenario, events_df = load_scenario(scenarios_path, events_path, args.scenario)

    # 2. Convert to list of dicts for triage
    events = events_df.to_dict(orient="records")

    # 3. Triage
    triaged = triage_events(events)

    # 4. Execute playbook
    playbook_log = execute_playbook(triaged, scenario)

    # 5. Generate AAR
    report_path = generate_aar(playbook_log, scenario, args.output)
    print(f"After-Action Report written to: {report_path}")


if __name__ == "__main__":
    main()
