"""Scenario and event-stream loader."""

from __future__ import annotations


def load_scenario(
    scenarios_path: str,
    events_path: str,
    scenario_id: str,
) -> tuple:
    """Load a scenario definition and its associated events.

    Parameters
    ----------
    scenarios_path : str
        Path to scenarios.json.
    events_path : str
        Path to event_stream.csv.
    scenario_id : str
        Which scenario to load (e.g. "S1", "S2", "S3").

    Returns
    -------
    tuple
        (scenario_dict, events_dataframe) where scenario_dict is the
        matching entry from scenarios.json and events_dataframe is a
        pandas DataFrame filtered to this scenario's events.
    """
    raise NotImplementedError("load_scenario is not yet implemented")
