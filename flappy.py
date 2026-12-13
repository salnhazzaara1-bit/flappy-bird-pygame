import random
import sys

import pygame

pygame.init()

# ---------- Pengaturan game ----------
WIDTH, HEIGHT = 400, 600
FPS = 60
GRAVITY = 0.5
JUMP_STRENGTH = -8
PIPE_SPEED = 3
PIPE_GAP = 160
PIPE_WIDTH = 60
BIRD_X = 80
BIRD_SIZE = 34
SPAWN_EVENT = pygame.USEREVENT + 1

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 56)
small_font = pygame.font.SysFont(None, 30)
pygame.time.set_timer(SPAWN_EVENT, 1500)


def reset_game():
    global bird_y, bird_vel, pipes, score, game_active
    bird_y = HEIGHT // 2
    bird_vel = 0
    pipes = []
    score = 0
    game_active = True


def pipe_rects(pipe):
    top = pygame.Rect(pipe["x"], 0, PIPE_WIDTH, pipe["gap_y"])
    bottom_y = pipe["gap_y"] + PIPE_GAP
    bottom = pygame.Rect(pipe["x"], bottom_y, PIPE_WIDTH, HEIGHT - bottom_y)
    return top, bottom


reset_game()

while True:
    # 1. Input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game_active:
                bird_vel = JUMP_STRENGTH
            else:
                reset_game()
        if event.type == SPAWN_EVENT and game_active:
            gap_y = random.randint(100, HEIGHT - 100 - PIPE_GAP)
            pipes.append({"x": WIDTH, "gap_y": gap_y, "passed": False})

    # 2. Update
    if game_active:
        bird_vel += GRAVITY
        bird_y += bird_vel
        bird_rect = pygame.Rect(BIRD_X, int(bird_y), BIRD_SIZE, BIRD_SIZE)

        for pipe in pipes:
            pipe["x"] -= PIPE_SPEED
            top, bottom = pipe_rects(pipe)
            if bird_rect.colliderect(top) or bird_rect.colliderect(bottom):
                game_active = False
            if not pipe["passed"] and pipe["x"] + PIPE_WIDTH < BIRD_X:
                pipe["passed"] = True
                score += 1

        pipes = [p for p in pipes if p["x"] > -PIPE_WIDTH]

        if bird_rect.top < 0 or bird_rect.bottom > HEIGHT:
            game_active = False

    # 3. Draw
    screen.fill((135, 206, 235))
    for pipe in pipes:
        for rect in pipe_rects(pipe):
            pygame.draw.rect(screen, (60, 170, 60), rect)
    pygame.draw.rect(screen, (250, 210, 40),
                     (BIRD_X, int(bird_y), BIRD_SIZE, BIRD_SIZE), border_radius=8)

    score_text = font.render(str(score), True, (255, 255, 255))
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 30))

    if not game_active:
        over = font.render("Game Over", True, (200, 30, 30))
        hint = small_font.render("Tekan SPASI untuk main lagi", True, (255, 255, 255))
        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, HEIGHT // 2 - 40))
        screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 + 10))

    pygame.display.flip()
    clock.tick(FPS)