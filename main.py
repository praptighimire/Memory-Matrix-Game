# main.py
import pygame
import time
from config import *
from grid import draw_grid, get_tile_at_pos, animate_highlight, animate_pulse
from pattern import generate_pattern

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption("Memory Matrix")
clock = pygame.time.Clock()

# Load sounds
try:
    success_sound = pygame.mixer.Sound("assets/sound/success.wav")
    success_sound.set_volume(SUCCESS_VOLUME)
except pygame.error:
    success_sound = None

try:
    fail_sound = pygame.mixer.Sound("assets/sound/fail.wav")
    fail_sound.set_volume(FAIL_VOLUME)
except pygame.error:
    fail_sound = None

def draw_text(screen, text, font_size, color, x, y):
    font = pygame.font.SysFont(None, font_size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

def start_screen():
    screen.fill(COLORS["background"])
    draw_text(screen, "Memory Matrix", FONT_SIZE_GAME_OVER, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 4)
    draw_text(screen, "Instructions:", FONT_SIZE_INSTRUCTIONS, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 3)
    draw_text(screen, "Watch the pattern, then click the tiles in the same order.", FONT_SIZE_INSTRUCTIONS, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 3 + 40)
    draw_text(screen, "Press SPACE to start", FONT_SIZE_INSTRUCTIONS, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 2)
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                waiting = False

def game_over_screen(level, score):
    screen.fill(COLORS["background"])
    draw_text(screen, "Game Over!", FONT_SIZE_GAME_OVER, COLORS["wrong"], WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 4)
    draw_text(screen, f"Final Level: {level}", FONT_SIZE_LEVEL, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 3)
    draw_text(screen, f"Score: {score}", FONT_SIZE_SCORE, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 3 + 50)
    draw_text(screen, "Press R to Restart or ESC to Quit", FONT_SIZE_INSTRUCTIONS, TEXT_COLOR, WINDOW_SIZE[0] // 4, WINDOW_SIZE[1] // 2)
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True  # Restart
                elif event.key == pygame.K_ESCAPE:
                    return False  # Quit

def main():
    while True:
        start_screen()
        level = 1
        score = 0
        running = True

        while running:
            # Dynamic background shift for uniqueness
            bg_color = tuple(min(255, c + level * 2) for c in COLORS["background"])
            screen.fill(bg_color)

            pattern = generate_pattern(level)
            clicked = []

            # Show pattern with animation
            animate_highlight(screen, pattern)
            pygame.time.delay(SHOW_PATTERN_TIME // 2)  # Half time for fade out
            screen.fill(bg_color)
            draw_grid(screen)
            pygame.display.flip()

            # Player input phase
            input_start = time.time()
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
                            # Pulse effect on click
                            animate_pulse(screen, [tile])
                            draw_grid(screen, clicked_positions=clicked)
                            pygame.display.flip()

                # Display level and score
                draw_text(screen, f"Level: {level}", FONT_SIZE_LEVEL, TEXT_COLOR, 10, 10)
                draw_text(screen, f"Score: {score}", FONT_SIZE_SCORE, TEXT_COLOR, 10, 50)
                pygame.display.flip()

            if sorted(clicked) == sorted(pattern):
                if success_sound:
                    success_sound.play()
                score += level * 10
                level += 1
                pygame.time.delay(500)
            else:
                if fail_sound:
                    fail_sound.play()
                pygame.time.delay(1000)
                if not game_over_screen(level, score):
                    pygame.quit()
                    exit()
                else:
                    break  # Restart

        if not running:
            break

    pygame.quit()

if __name__ == "__main__":
    main()
