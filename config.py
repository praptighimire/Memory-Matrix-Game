# config.py
GRID_SIZE = 4
TILE_SIZE = 100
TILE_MARGIN = 10
WINDOW_SIZE = (GRID_SIZE * (TILE_SIZE + TILE_MARGIN) + TILE_MARGIN,
               GRID_SIZE * (TILE_SIZE + TILE_MARGIN) + TILE_MARGIN)

SHOW_PATTERN_TIME = 1000  # milliseconds
LEVEL_UP_PATTERN_LENGTH = 1  # add one tile per level
FADE_DURATION = 300  # milliseconds for highlight fade in/out
PULSE_DURATION = 200  # milliseconds for tile pulse effect

# UI Constants
FONT_SIZE_LEVEL = 36
FONT_SIZE_SCORE = 24
FONT_SIZE_GAME_OVER = 72
FONT_SIZE_INSTRUCTIONS = 28
TEXT_COLOR = (255, 255, 255)
BUTTON_COLOR = (100, 100, 100)
BUTTON_HOVER_COLOR = (150, 150, 150)

# Sound Volumes
SUCCESS_VOLUME = 0.5
FAIL_VOLUME = 0.5

COLORS = {
    "background": (30, 30, 30),
    "tile": (70, 70, 70),
    "highlight": (0, 200, 255),
    "correct": (0, 255, 100),
    "wrong": (255, 50, 50),
    "pulse": (100, 220, 255),  # for pulsing effect
    "level_bg_shift": (40, 40, 40)  # slight shift per level
}
