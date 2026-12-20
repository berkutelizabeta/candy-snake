import json
import tempfile
import unittest
from pathlib import Path

from game.game import GameState
from game.storage import save_result


class TestStorage(unittest.TestCase):
    def test_saves_json_record(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "results.json"
            game = GameState(player="TestPlayer", difficulty="easy")
            record = save_result(game, target)
            data = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(data[0]["player"], "TestPlayer")
            self.assertEqual(data[0]["score"], 0)
            self.assertEqual(record["difficulty"], "easy")


if __name__ == "__main__":
    unittest.main()
