import random
import sys

import pygame

pygame.init()

WIDTH, HEIGHT = 400, 600
FPS = 60
GRAVITY = 0.5
JUMP_STRENGTH = -8
BIRD_X = 80
BIRD_SIZE = 34
PIPE_SPEED = 3
PIPE_GAP = 160
PIPE_WIDTH = 60
SPAWN_EVENT = pygame.USEREVENT + 1

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 56)
pygame.time.set_timer(SPAWN_EVENT, 1500)

bird_y = HEIGHT // 2
bird_vel = 0
pipes = []
game_active = True


def pipe_rects(pipe):
    top = pygame.Rect(pipe["x"], 0, PIPE_WIDTH, pipe["gap_y"])
    bottom_y = pipe["gap_y"] + PIPE_GAP
    bottom = pygame.Rect(pipe["x"], bottom_y, PIPE_WIDTH, HEIGHT - bottom_y)
    return top, bottom


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game_active:
                bird_vel = JUMP_STRENGTH
        if event.type == SPAWN_EVENT and game_active:
            gap_y = random.randint(100, HEIGHT - 100 - PIPE_GAP)
            pipes.append({"x": WIDTH, "gap_y": gap_y, "passed": False})

    if game_active:
        bird_vel += GRAVITY
        bird_y += bird_vel
        bird_rect = pygame.Rect(BIRD_X, int(bird_y), BIRD_SIZE, BIRD_SIZE)

        for pipe in pipes:
            pipe["x"] -= PIPE_SPEED
            top, bottom = pipe_rects(pipe)
            if bird_rect.colliderect(top) or bird_rect.colliderect(bottom):
                game_active = False

        pipes = [p for p in pipes if p["x"] > -PIPE_WIDTH]

        if bird_rect.top < 0 or bird_rect.bottom > HEIGHT:
            game_active = False

    screen.fill((135, 206, 235))   # warna langit
    for pipe in pipes:
        for rect in pipe_rects(pipe):
            pygame.draw.rect(screen, (60, 170, 60), rect)   # warna pipa
    pygame.draw.rect(screen, (250, 210, 40),
                     (BIRD_X, int(bird_y), BIRD_SIZE, BIRD_SIZE), border_radius=8)

    if not game_active:
        over = font.render("Game Over", True, (200, 30, 30))
        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, HEIGHT // 2 - 40))

    pygame.display.flip()
    clock.tick(FPS)