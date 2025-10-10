# main.py
import pygame
import time
from config import *
from grid import draw_grid, get_tile_at_pos
from pattern import generate_pattern

pygame.init()
screen = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption("Memory Matrix")
clock = pygame.time.Clock()

def main():
    level = 1
    running = True

    while running:
        pattern = generate_pattern(level)
        clicked = []

        # Show pattern
        draw_grid(screen, highlight_positions=pattern)
        pygame.display.flip()
        pygame.time.delay(SHOW_PATTERN_TIME)
        screen.fill(COLORS["background"])
        draw_grid(screen)
        pygame.display.flip()

        # Player input phase
        while len(clicked) < len(pattern):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    break
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    tile = get_tile_at_pos(pos)
                    if tile and tile not in clicked:
                        clicked.append(tile)
                        draw_grid(screen, clicked_positions=clicked)
                        pygame.display.flip()

        if sorted(clicked) == sorted(pattern):
            level += 1
            print(f"Level up! Now at level {level}")
            pygame.time.delay(500)
        else:
            print("Game Over!")
            font = pygame.font.SysFont(None, 72)
            text = font.render("Game Over", True, COLORS["wrong"])
            screen.blit(text, (WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 3))
            pygame.display.flip()
            pygame.time.delay(2000)
            running = False

    pygame.quit()

if __name__ == "__main__":
    main()
