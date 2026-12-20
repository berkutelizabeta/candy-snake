import unittest

from game.snake import Snake


class TestSnake(unittest.TestCase):
    def test_moves_one_cell(self):
        snake = Snake(start=(5, 5))
        snake.move()
        self.assertEqual(snake.head, (6, 5))

    def test_grows(self):
        snake = Snake(start=(5, 5))
        old_length = len(snake.body)
        snake.grow()
        snake.move()
        self.assertEqual(len(snake.body), old_length + 1)

    def test_cannot_reverse_direction(self):
        snake = Snake(start=(5, 5))
        snake.change_direction((-1, 0))
        snake.move()
        self.assertEqual(snake.head, (6, 5))


if __name__ == "__main__":
    unittest.main()
