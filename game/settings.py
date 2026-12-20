"""Visual and gameplay settings."""
TITLE = "Candy Snake"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 640
CELL_SIZE = 25
GRID_WIDTH = 28
GRID_HEIGHT = 20
BOARD_LEFT = (WINDOW_WIDTH - GRID_WIDTH * CELL_SIZE) // 2
BOARD_TOP = 115
BOARD_WIDTH = GRID_WIDTH * CELL_SIZE
BOARD_HEIGHT = GRID_HEIGHT * CELL_SIZE

# Pastel palette: RGB tuples.
BACKGROUND = (255, 242, 248)
BOARD_COLOR = (255, 250, 253)
GRID_COLOR = (246, 224, 237)
PINK = (235, 137, 180)
DARK = (105, 75, 100)
MINT = (126, 211, 183)
MINT_DARK = (83, 174, 148)
LAVENDER = (190, 170, 226)
STRAWBERRY = (238, 91, 112)
CHOCOLATE = (125, 78, 64)
WHITE = (255, 255, 255)
YELLOW = (255, 211, 112)
DIFFICULTIES = {
    "easy": {"speed": 7},
    "normal": {"speed": 10},
    "hard": {"speed": 14},
}

FOOD_TYPES = {
    "strawberry": {"points": 10, "color": STRAWBERRY, "symbol": "♥"},
    "donut": {"points": 20, "color": YELLOW, "symbol": "●"},
    "lollipop": {"points": 30, "color": LAVENDER, "symbol": "★"},
}
