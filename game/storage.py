"""JSON persistence for completed game sessions."""

import json
from datetime import datetime
from pathlib import Path


RESULTS_FILE = Path("results/results.json")


def save_result(state, path=RESULTS_FILE):
    """Append a game session to a JSON results file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    records = []
    if path.exists():
        try:
            records = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(records, list):
                records = []
        except (json.JSONDecodeError, OSError):
            records = []
