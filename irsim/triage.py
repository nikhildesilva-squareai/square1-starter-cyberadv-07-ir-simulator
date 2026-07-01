"""Event triage engine."""

from __future__ import annotations


def triage_events(events: list[dict]) -> list[dict]:
    """Classify and prioritise each event for analyst response.

    Parameters
    ----------
    events : list[dict]
        Raw event records (dicts with keys matching event_stream.csv columns).

    Returns
    -------
    list[dict]
        Each input event augmented with at least a ``priority`` key
        (e.g. "P1", "P2", "P3", "P4") based on severity assessment,
        required action, and time pressure.
    """
    raise NotImplementedError("triage_events is not yet implemented")
