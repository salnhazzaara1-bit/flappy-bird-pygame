import sys

import pygame

pygame.init()

WIDTH, HEIGHT = 400, 600
FPS = 60

GRAVITY = 0.5
JUMP_STRENGTH = -8
BIRD_X = 80
BIRD_SIZE = 34

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

bird_y = HEIGHT // 2
bird_vel = 0
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird_vel = JUMP_STRENGTH

    bird_vel += GRAVITY
    bird_y += bird_vel

    screen.fill((135, 206, 235))   # warna langit
    pygame.draw.rect(screen, (250, 210, 40),
                     (BIRD_X, int(bird_y), BIRD_SIZE, BIRD_SIZE), border_radius=8)
    pygame.display.flip()
    clock.tick(FPS)