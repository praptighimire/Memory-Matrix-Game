# grid.py
import pygame
from config import TILE_SIZE, TILE_MARGIN, COLORS, GRID_SIZE

def draw_grid(screen, highlight_positions=None, clicked_positions=None):
    if highlight_positions is None:
        highlight_positions = []
    if clicked_positions is None:
        clicked_positions = []

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            x = TILE_MARGIN + col * (TILE_SIZE + TILE_MARGIN)
            y = TILE_MARGIN + row * (TILE_SIZE + TILE_MARGIN)
            rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)

            if (row, col) in highlight_positions:
                color = COLORS["highlight"]
            elif (row, col) in clicked_positions:
                color = COLORS["correct"]
            else:
                color = COLORS["tile"]

            pygame.draw.rect(screen, color, rect)

def get_tile_at_pos(pos):
    x, y = pos
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            tile_x = TILE_MARGIN + col * (TILE_SIZE + TILE_MARGIN)
            tile_y = TILE_MARGIN + row * (TILE_SIZE + TILE_MARGIN)
            rect = pygame.Rect(tile_x, tile_y, TILE_SIZE, TILE_SIZE)
            if rect.collidepoint(x, y):
                return (row, col)
    return None
