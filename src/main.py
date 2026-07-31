import pygame

from settings import *
from car import Car

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

clock = pygame.time.Clock()

car = Car()

running = True

while running:

    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    car.update()

    screen.fill(BACKGROUND)

    pygame.draw.rect(screen, ROAD_COLOR, (250, 0, 700, HEIGHT))

    car.draw(screen)

    pygame.display.flip()

pygame.quit()