"""JSON persistence for completed game sessions."""
import json
from datetime import datetime
from pathlib import Path

RESULTS_FILE = Path(__file__).resolve().parent.parent / "results" / "results.json"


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

    record = {
        "player": state.player,
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "difficulty": state.difficulty,
        "score": state.score,
        "attempts_left": state.attempts,
        "speed": state.speed,
    }
    records.append(record)
    path.write_text(
        json.dumps(records, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )
    return record
