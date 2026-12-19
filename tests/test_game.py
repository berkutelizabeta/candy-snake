import unittest

from game.game import GameState


class TestGameState(unittest.TestCase):
    def test_initial_state(self):
        game = GameState(player="Mia", attempts=2)
        self.assertEqual(game.player, "Mia")
        self.assertEqual(game.attempts, 2)
        self.assertEqual(game.score, 0)
        self.assertFalse(game.game_over)
        # пока не проверяются начальное положение змейки и еда

    def test_wall_collision_uses_attempt(self):
        game = GameState(attempts=2)
        game.snake.body.clear()
        game.snake.body.extend([(27, 5), (26, 5), (25, 5)])
        game.snake.direction = (1, 0)
        game.snake.next_direction = (1, 0)
        game.update()
        self.assertEqual(game.attempts, 1)
        self.assertFalse(game.game_over)

    def test_last_attempt_ends_game(self):
        game = GameState(attempts=1)
        game.snake.body.clear()
        game.snake.body.extend([(27, 5), (26, 5), (25, 5)])
        game.snake.direction = (1, 0)
        game.snake.next_direction = (1, 0)
        game.update()
        self.assertTrue(game.game_over)
        self.assertEqual(game.attempts, 0)

    # добавить тесты на подбор еды, рост змейки и сброс игры

    def test_pause_prevents_update(self):
        game = GameState()
        before = list(game.snake.body)
        game.paused = True
        game.update()
        self.assertEqual(list(game.snake.body), before)


if __name__ == "__main__":
    unittest.main()
