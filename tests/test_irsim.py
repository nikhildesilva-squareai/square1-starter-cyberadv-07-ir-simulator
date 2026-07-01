"""Tests for irsim package — all three should FAIL against stubs."""

import csv
import json
import os

import pytest

from irsim.loader import load_scenario
from irsim.triage import triage_events
from irsim.playbook import execute_playbook


# ── Fixtures ────────────────────────────────────────────────────────────────


@pytest.fixture
def tiny_scenario(tmp_path):
    """Create minimal scenario JSON and events CSV in tmp_path."""
    scenarios = [
        {
            "scenario_id": "S1",
            "name": "Test Scenario",
            "description": "A minimal test scenario",
            "severity": "high",
            "attack_vector": "phishing",
            "affected_systems": ["workstations"],
            "playbook_phases": ["detection", "containment"],
        }
    ]
    scenarios_path = tmp_path / "scenarios.json"
    scenarios_path.write_text(json.dumps(scenarios))

    events_path = tmp_path / "event_stream.csv"
    fieldnames = [
        "event_id", "timestamp", "scenario_id", "event_source",
        "event_type", "severity", "description", "hostname",
        "user", "requires_action", "correct_action", "time_pressure",
    ]
    rows = [
        {
            "event_id": "EVT-00001",
            "timestamp": "2026-03-10T08:15:00",
            "scenario_id": "S1",
            "event_source": "edr",
            "event_type": "alert",
            "severity": "high",
            "description": "Suspicious process on WS-01",
            "hostname": "WS-01",
            "user": "jdoe",
            "requires_action": "true",
            "correct_action": "contain",
            "time_pressure": "30",
        },
        {
            "event_id": "EVT-00002",
            "timestamp": "2026-03-10T08:20:00",
            "scenario_id": "S1",
            "event_source": "siem",
            "event_type": "log",
            "severity": "info",
            "description": "Routine log entry",
            "hostname": "WS-01",
            "user": "system",
            "requires_action": "false",
            "correct_action": "none",
            "time_pressure": "0",
        },
    ]
    with open(events_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return str(scenarios_path), str(events_path)


# ── Tests ───────────────────────────────────────────────────────────────────


def test_load_scenario_returns_events(tiny_scenario):
    """load_scenario should return a (dict, DataFrame) tuple with events."""
    scenarios_path, events_path = tiny_scenario
    result = load_scenario(scenarios_path, events_path, "S1")

    assert isinstance(result, tuple), "load_scenario must return a tuple"
    scenario_def, events_df = result
    assert isinstance(scenario_def, dict), "First element must be a scenario dict"
    assert len(events_df) == 2, "Should load both events for scenario S1"
    assert "event_id" in events_df.columns, "DataFrame must have event_id column"


def test_triage_classifies_severity():
    """triage_events should add a 'priority' key to each event."""
    events = [
        {
            "event_id": "EVT-00001",
            "severity": "critical",
            "requires_action": "true",
            "time_pressure": 10,
        },
        {
            "event_id": "EVT-00002",
            "severity": "info",
            "requires_action": "false",
            "time_pressure": 0,
        },
    ]
    triaged = triage_events(events)

    assert isinstance(triaged, list), "triage_events must return a list"
    assert len(triaged) == 2, "Should return same number of events"
    for event in triaged:
        assert "priority" in event, f"Event {event['event_id']} missing 'priority' key"


def test_playbook_produces_actions():
    """execute_playbook should return a non-empty action log."""
    triaged = [
        {
            "event_id": "EVT-00001",
            "severity": "high",
            "requires_action": "true",
            "priority": "P1",
            "correct_action": "contain",
        },
    ]
    scenario = {
        "scenario_id": "S1",
        "name": "Test",
        "playbook_phases": ["detection", "containment"],
    }
    log = execute_playbook(triaged, scenario)

    assert isinstance(log, list), "execute_playbook must return a list"
    assert len(log) > 0, "Action log must not be empty"
