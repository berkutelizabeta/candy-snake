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
