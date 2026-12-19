"""Food spawning and scoring."""
import random

from game.settings import FOOD_TYPES


class Food:
    """A collectible item placed on an unoccupied grid cell."""

    def __init__(self, position, kind="strawberry"):
        if kind not in FOOD_TYPES:
            raise ValueError(f"Unknown food type: {kind}")
        self.position = position
        self.kind = kind
        self.points = FOOD_TYPES[kind]["points"]
