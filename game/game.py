"""Основное состояние игры и её правила"""
from game.food import Food
from game.settings import GRID_HEIGHT, GRID_WIDTH
from game.snake import Snake


class GameState:
    """Хранит текущее состояние игрового сеанса и применяет правила игры"""

    def __init__(self, player="Player", difficulty="normal", speed=10, attempts=3):
        self.player = player
        self.difficulty = difficulty
        self.speed = speed  # НЕ связано с реальной скоростью игры
        self.initial_attempts = attempts
        # добавить проверку значений настроек
        self.reset()

    def reset(self):
        self.snake = Snake()
        self.score = 0
        self.attempts = self.initial_attempts
        self.paused = False
        self.game_over = False
        self.food = Food.random_food(set(self.snake.body), GRID_WIDTH, GRID_HEIGHT)
        # обработать ситуацию, когда свободных клеток нет

    def change_direction(self, direction):
        if not self.game_over:
            self.snake.change_direction(direction)

    def update(self):
        """Выполняет один игровой шаг (один такт игры)"""
        if self.paused or self.game_over:
            return

        new_head = self.snake.move()
        x, y = new_head
        hit_wall = x < 0 or y < 0 or x >= GRID_WIDTH or y >= GRID_HEIGHT
        # при обычном движении метод Snake.move() уже удалил хвост змейки
        # поэтому при проверке столкновения учитывается каждый сегмент тела после головы
        hit_self = new_head in list(self.snake.body)[1:]

        if hit_wall or hit_self:
            self._lose_attempt()
            return

        if self.food and new_head == self.food.position:
            self.score += self.food.points
            self.snake.grow(1)
            self.food = Food.random_food(
                set(self.snake.body), GRID_WIDTH, GRID_HEIGHT
            )
            if self.food is None:
                self.game_over = True

    def _lose_attempt(self):
        self.attempts -= 1
        if self.attempts <= 0:
            self.attempts = 0
            self.game_over = True
        else:
            self.snake.reset()
            # ВРЕМЕННО счет остается прежним после потери попытки
            self.food = Food.random_food(
                set(self.snake.body), GRID_WIDTH, GRID_HEIGHT
            )
