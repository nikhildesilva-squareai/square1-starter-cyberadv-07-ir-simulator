"""IR playbook executor."""

from __future__ import annotations


def execute_playbook(
    triaged: list[dict],
    scenario: dict,
) -> list[dict]:
    """Execute incident response actions following the scenario playbook.

    Walk through the scenario's IR phases in order, processing triaged
    events and recording decisions, timing, and deviations.

    Parameters
    ----------
    triaged : list[dict]
        Triaged events (output of ``triage_events``).
    scenario : dict
        Scenario definition from scenarios.json.

    Returns
    -------
    list[dict]
        Action log — each entry records the phase, event handled,
        action taken, timestamp, and any notes.
    """
    raise NotImplementedError("execute_playbook is not yet implemented")
