# grid.py
import pygame
import time
from config import TILE_SIZE, TILE_MARGIN, COLORS, GRID_SIZE, FADE_DURATION, PULSE_DURATION

def draw_grid(screen, highlight_positions=None, clicked_positions=None, fade_alpha=255, pulse_positions=None):
    if highlight_positions is None:
        highlight_positions = []
    if clicked_positions is None:
        clicked_positions = []
    if pulse_positions is None:
        pulse_positions = []

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            x = TILE_MARGIN + col * (TILE_SIZE + TILE_MARGIN)
            y = TILE_MARGIN + row * (TILE_SIZE + TILE_MARGIN)
            rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)

            if (row, col) in highlight_positions:
                # Fade in/out effect for highlights
                highlight_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                highlight_surface.set_alpha(fade_alpha)
                highlight_surface.fill(COLORS["highlight"])
                screen.blit(highlight_surface, (x, y))
            elif (row, col) in pulse_positions:
                # Pulse effect for uniqueness
                pulse_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                pulse_surface.fill(COLORS["pulse"])
                screen.blit(pulse_surface, (x, y))
            elif (row, col) in clicked_positions:
                color = COLORS["correct"]
                pygame.draw.rect(screen, color, rect)
            else:
                color = COLORS["tile"]
                pygame.draw.rect(screen, color, rect)

def animate_highlight(screen, highlight_positions, duration=FADE_DURATION):
    start_time = time.time()
    while (time.time() - start_time) * 1000 < duration:
        elapsed = (time.time() - start_time) * 1000
        alpha = int(255 * (1 - abs(2 * elapsed / duration - 1)))  # Fade in and out
        draw_grid(screen, highlight_positions=highlight_positions, fade_alpha=alpha)
        pygame.display.flip()
        pygame.time.delay(10)  # Small delay for smooth animation

def animate_pulse(screen, pulse_positions, duration=PULSE_DURATION):
    start_time = time.time()
    while (time.time() - start_time) * 1000 < duration:
        draw_grid(screen, pulse_positions=pulse_positions)
        pygame.display.flip()
        pygame.time.delay(10)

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
