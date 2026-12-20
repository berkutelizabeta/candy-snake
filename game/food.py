"""Food spawning and scoring."""
import random

from game.settings import FOOD_TYPES


class Food:
    """Предмет-коллекционный, размещённый на незанятой ячейке сетки»"""

    def __init__(self, position, kind="strawberry"):
        if kind not in FOOD_TYPES:
            raise ValueError(f"Unknown food type: {kind}")
        self.position = position
        self.kind = kind
        self.points = FOOD_TYPES[kind]["points"]
        
    @classmethod
    def random_food(cls, occupied, width, height, rng=None):
        """Create food at a free position, or return None if the board is full."""
        rng = rng or random
        free = [
            (x, y)
            for x in range(width)
            for y in range(height)
            if (x, y) not in occupied
        ]
        if not free:
            return None
        kind = rng.choices(
            population=list(FOOD_TYPES),
            weights=[6, 3, 1],
            k=1,
        )[0]
        return cls(rng.choice(free), kind)
