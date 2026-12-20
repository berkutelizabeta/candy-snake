"""Application entry point for Candy Snake."""
import argparse

import pygame

from game.game import GameState
from game.renderer import Renderer
from game.settings import DIFFICULTIES, WINDOW_HEIGHT, WINDOW_WIDTH, TITLE
from game.storage import save_result


def parse_args():
    """Parse command-line options."""
    parser = argparse.ArgumentParser(description="Candy Snake — pastel arcade game")
    parser.add_argument("--player", default="Player", help="player name")
    parser.add_argument(
        "--difficulty", choices=DIFFICULTIES.keys(), default="normal",
        help="game difficulty: easy, normal or hard"
    )
    parser.add_argument("--speed", type=int, default=None, help="game speed in FPS")
    parser.add_argument("--attempts", type=int, default=3, help="number of lives")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.attempts < 1:
        raise SystemExit("--attempts must be at least 1")
    if args.speed is not None and args.speed < 1:
        raise SystemExit("--speed must be at least 1")

    difficulty = DIFFICULTIES[args.difficulty]
    speed = args.speed if args.speed is not None else difficulty["speed"]

    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    state = GameState(
        player=args.player,
        difficulty=args.difficulty,
        speed=speed,
        attempts=args.attempts,
    )
    renderer = Renderer(screen)
    running = True
    accumulator = 0.0
    step_ms = 1000 / speed

    while running:
        dt = clock.tick(60)
        accumulator += dt

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in (pygame.K_UP, pygame.K_w):
                    state.change_direction((0, -1))
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    state.change_direction((0, 1))
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    state.change_direction((-1, 0))
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    state.change_direction((1, 0))
                elif event.key == pygame.K_SPACE and not state.game_over:
                    state.paused = not state.paused
                elif event.key == pygame.K_RETURN and state.game_over:
                    save_result(state)
                    state.reset()
                    accumulator = 0

        if not state.paused and not state.game_over:
            while accumulator >= step_ms:
                state.update()
                accumulator -= step_ms
                if state.game_over:
                    save_result(state)
                    break
        else:
            accumulator = 0

        renderer.draw(state)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
