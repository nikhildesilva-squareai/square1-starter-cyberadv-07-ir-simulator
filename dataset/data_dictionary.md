# Data Dictionary — P07 Comprehensive Incident Response Simulator

> Synthetic data, wholly owned by Square 1 AI. Free for enrolled learners.

## Dataset overview

This dataset drives a multi-scenario incident response training simulator. Three distinct IR scenarios unfold through a shared event stream, letting analysts practise triage, containment decisions, and after-action reporting under realistic time pressure.

---

## `scenarios.json`

| Field | Type | Description |
|---|---|---|
| `scenario_id` | string | Unique scenario identifier (S1, S2, S3) |
| `name` | string | Human-readable scenario title |
| `description` | string | Brief narrative of the incident |
| `severity` | string | Overall severity rating (high, critical) |
| `attack_vector` | string | Initial attack vector category |
| `affected_systems` | array[string] | System categories impacted |
| `playbook_phases` | array[string] | Ordered IR phases the scenario exercises |

---

## `event_stream.csv`

| Column | Type | Description |
|---|---|---|
| `event_id` | string | Unique event identifier (EVT-00001 … EVT-04050) |
| `timestamp` | string (ISO 8601) | When the event was generated |
| `scenario_id` | string | Which scenario this event belongs to (S1, S2, S3) |
| `event_source` | string | Originating system — edr, siem, firewall, email_gateway, dlp, ticketing |
| `event_type` | string | Category — alert, log, ticket, notification |
| `severity` | string | Event severity — info, low, medium, high, critical |
| `description` | string | Free-text event description |
| `hostname` | string | Affected host identifier |
| `user` | string | Associated user account |
| `requires_action` | boolean | Whether this event demands an analyst response |
| `correct_action` | string | **Answer key** — the ideal analyst response (contain, investigate, escalate, communicate, recover, none) |
| `time_pressure` | integer | Minutes until the event should be escalated (0 = no urgency) |

### Design notes

- Each scenario contains a mix of true indicators and routine noise to simulate realistic SOC alert fatigue.
- Events are chronologically ordered within each scenario; cross-scenario timestamps do not overlap.
- The `correct_action` column serves as the grading key and is excluded from learner-facing distributions.
- All IP addresses use RFC 5737 documentation ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24). No real infrastructure is referenced.
- Hostnames and usernames are fictional.
