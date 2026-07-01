# Comprehensive Incident Response Simulator — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Advanced Cybersecurity · Project 7.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🛡️ **Defensive & self-contained.** The core task runs offline on the included synthetic data (or a bundled local app on `127.0.0.1`) — no live targets, cloud, or network needed, and **no answer key ships**. All techniques are for **authorized testing on the provided material only**. The named heavy tool is a **stretch goal**.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Comprehensive Incident Response Simulator — Starter

**Square 1 AI** · Advanced Cybersecurity · Project 7

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Place the dataset files in a `data/` directory at the project root.

## Task

Build an incident response simulator that loads scenarios and event streams, triages alerts using playbook logic, and generates a post-incident report with timeline and response metrics.

Your entry point is `simulate.py`. The package skeleton is in `irsim/` — every public function currently raises `NotImplementedError`. Implement them.

## Tests

Three contract tests define the expected interface:

```bash
pytest
```

All three must pass before submission. They use small inline data and never touch the full dataset.

## Structure

```
simulate.py              # Entry point — wires the pipeline
irsim/
  __init__.py             # Public API
  loader.py               # load_scenarios(), load_events()
  triage.py               # triage_alerts()
  playbook.py             # execute_playbook()
  report.py               # generate_report()
tests/
  test_irsim.py           # 3 contract tests
```
