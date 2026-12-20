"""Функции отрисовки игры с помощью Pygame"""
import pygame

from game.settings import (
    BACKGROUND, BOARD_COLOR, BOARD_HEIGHT, BOARD_LEFT, BOARD_TOP,
    BOARD_WIDTH, CELL_SIZE, CHOCOLATE, DARK, FOOD_TYPES, GRID_COLOR,
    GRID_HEIGHT, GRID_WIDTH, LAVENDER, MINT, MINT_DARK, PINK, WHITE,
    WINDOW_HEIGHT, WINDOW_WIDTH, YELLOW,
)


class Renderer:
    """Отображает меню, игровое поле, змейку, еду и информацию о состоянии игры"""

    def __init__(self, screen):
        self.screen = screen
        self.title_font = pygame.font.SysFont("arial", 35, bold=True)
        self.heading_font = pygame.font.SysFont("arial", 27, bold=True)
        self.font = pygame.font.SysFont("arial", 21)
        self.small_font = pygame.font.SysFont("arial", 16)

    def _text(self, text, font, color, center):
        surface = font.render(str(text), True, color)
        self.screen.blit(surface, surface.get_rect(center=center))

    def draw(self, state):
        self.screen.fill(BACKGROUND)
        self._text("Candy Snake", self.title_font, PINK, (WINDOW_WIDTH // 2, 42))
        self._text(
            f"Player: {state.player}     Score: {state.score}     "
            f"Lives: {state.attempts}",
            self.font, WHITE, (WINDOW_WIDTH // 2, 88)
        )
        self._draw_board()
        self._draw_food(state)
        self._draw_snake(state)

        self._text(
            "Move: arrows / WASD     Pause: SPACE     Exit: ESC",
            self.small_font, DARK, (WINDOW_WIDTH // 2, 632)
        )

        if state.paused:
            self._overlay("PAUSED", "Press SPACE to continue")
        elif state.game_over:
            self._overlay("GAME OVER", "Press ENTER to play again")

    def _draw_board(self):
        board = pygame.Rect(BOARD_LEFT, BOARD_TOP, BOARD_WIDTH, BOARD_HEIGHT)
        pygame.draw.rect(self.screen, BOARD_COLOR, board, border_radius=14)
        pygame.draw.rect(self.screen, PINK, board, width=3, border_radius=14)
        for x in range(GRID_WIDTH + 1):
            px = BOARD_LEFT + x * CELL_SIZE
            pygame.draw.line(
                self.screen, GRID_COLOR, (px, BOARD_TOP),
                (px, BOARD_TOP + BOARD_HEIGHT), 1
            )
        for y in range(GRID_HEIGHT + 1):
            py = BOARD_TOP + y * CELL_SIZE
            pygame.draw.line(
                self.screen, GRID_COLOR, (BOARD_LEFT, py),
                (BOARD_LEFT + BOARD_WIDTH, py), 1
            )

    def _cell_rect(self, position, inset=2):
        x, y = position
        return pygame.Rect(
            BOARD_LEFT + x * CELL_SIZE + inset,
            BOARD_TOP + y * CELL_SIZE + inset,
            CELL_SIZE - inset * 2,
            CELL_SIZE - inset * 2,
        )

    def _draw_snake(self, state):
        for index, segment in enumerate(state.snake.body):
            rect = self._cell_rect(segment, 2)
            color = MINT_DARK if index == 0 else MINT
            pygame.draw.rect(self.screen, color, rect, border_radius=8)
            if index == 0:
                eye_y = rect.y + 7
                pygame.draw.circle(self.screen, WHITE, (rect.x + 7, eye_y), 3)
                pygame.draw.circle(self.screen, WHITE, (rect.right - 7, eye_y), 3)
                pygame.draw.circle(self.screen, DARK, (rect.x + 7, eye_y), 1)
                pygame.draw.circle(self.screen, DARK, (rect.right - 7, eye_y), 1)

    def _draw_food(self, state):
        if not state.food:
            return
        rect = self._cell_rect(state.food.position, 3)
        color = FOOD_TYPES[state.food.kind]["color"]
        center = rect.center
        if state.food.kind == "strawberry":
            pygame.draw.circle(self.screen, color, center, 9)
            pygame.draw.polygon(
                self.screen, MINT_DARK,
                [(center[0] - 5, center[1] - 7),
                 (center[0], center[1] - 13),
                 (center[0] + 5, center[1] - 7)]
            )
        elif state.food.kind == "donut":
            pygame.draw.circle(self.screen, color, center, 10)
            pygame.draw.circle(self.screen, BOARD_COLOR, center, 4)
        else:
            pygame.draw.circle(self.screen, LAVENDER, center, 8)
            pygame.draw.line(
                self.screen, CHOCOLATE,
                (center[0] + 5, center[1] + 5),
                (center[0] + 10, center[1] + 12), 3
            )

    def _overlay(self, title, subtitle):
        shade = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        shade.fill((255, 242, 248, 205))
        self.screen.blit(shade, (0, 0))
        self._text(title, self.title_font, PINK, (WINDOW_WIDTH // 2, 285))
        self._text(subtitle, self.font, DARK, (WINDOW_WIDTH // 2, 335))
