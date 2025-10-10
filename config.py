# config.py
GRID_SIZE = 4
TILE_SIZE = 100
TILE_MARGIN = 10
WINDOW_SIZE = (GRID_SIZE * (TILE_SIZE + TILE_MARGIN) + TILE_MARGIN,
               GRID_SIZE * (TILE_SIZE + TILE_MARGIN) + TILE_MARGIN)

SHOW_PATTERN_TIME = 1000  # milliseconds
LEVEL_UP_PATTERN_LENGTH = 1  # add one tile per level

COLORS = {
    "background": (30, 30, 30),
    "tile": (70, 70, 70),
    "highlight": (0, 200, 255),
    "correct": (0, 255, 100),
    "wrong": (255, 50, 50)
}
