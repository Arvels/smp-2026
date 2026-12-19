"""Робота 13: Моя гра».

Керування: стрілки або WASD. Збирайте золоті монети.
Потрібно: py -m pip install pygame-ce
"""
import random

import pygame

SHYRYNA, VYSOTA = 640, 480

pygame.init()
ekran = pygame.display.set_mode((SHYRYNA, VYSOTA))
pygame.display.set_caption("Моя гра")
hodynnyk = pygame.time.Clock()
shryft = pygame.font.SysFont("arial", 24)

gravets = pygame.Rect(300, 220, 40, 40)
shvydkist_gravtsia = 5
moneta = pygame.Rect(260, 220, 30, 30)
shvydkist_monety = 4
rakhunok = 0

pratsiuie = True
while pratsiuie:
    for podiia in pygame.event.get():
        if podiia.type == pygame.QUIT:
            pratsiuie = False

    klavishi = pygame.key.get_pressed()
    if klavishi[pygame.K_LEFT] or klavishi[pygame.K_a]:
        gravets.x -= shvydkist_gravtsia
    if klavishi[pygame.K_RIGHT] or klavishi[pygame.K_d]:
        gravets.x += shvydkist_gravtsia
    if klavishi[pygame.K_UP] or klavishi[pygame.K_w]:
        gravets.y -= shvydkist_gravtsia
    if klavishi[pygame.K_DOWN] or klavishi[pygame.K_s]:
        gravets.y += shvydkist_gravtsia

    gravets.clamp_ip(ekran.get_rect())
    moneta.x += shvydkist_monety
    if moneta.right >= SHYRYNA:
        moneta.right = SHYRYNA
        shvydkist_monety = -abs(shvydkist_monety)
    elif moneta.left <= 0:
        moneta.left = 0
        shvydkist_monety = abs(shvydkist_monety)

    if gravets.colliderect(moneta):
        rakhunok += 1
        moneta.topleft = (0, random.randint(80, VYSOTA - 40))
        shvydkist_monety = abs(shvydkist_monety)

    ekran.fill((30, 30, 40))
    pygame.draw.rect(ekran, (80, 200, 120), gravets)
    pygame.draw.ellipse(ekran, (255, 210, 60), moneta)
    tekst = shryft.render(f"Рахунок: {rakhunok}", True, (255, 255, 255))
    ekran.blit(tekst, (10, 10))
    pygame.display.flip()

    hodynnyk.tick(60)

pygame.quit()
