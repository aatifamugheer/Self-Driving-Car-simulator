import pygame
import math
import os
from settings import *


class Car:

    def __init__(self):

        self.x = WIDTH // 2
        self.y = HEIGHT // 2

        self.angle = 0
        self.speed = 0

        self.width = CAR_WIDTH
        self.height = CAR_HEIGHT

        image_path = os.path.join("assets", "images", "car.png")
        self.original_image = pygame.image.load(image_path).convert_alpha()
        self.original_image = pygame.transform.scale(
            self.original_image,
            (self.width, self.height)
        )

    def update(self):

        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            self.speed += ACCELERATION

        elif keys[pygame.K_DOWN]:
            self.speed -= ACCELERATION

        else:
            if self.speed > 0:
                self.speed -= FRICTION
            elif self.speed < 0:
                self.speed += FRICTION

        self.speed = max(-MAX_SPEED / 2, min(MAX_SPEED, self.speed))

        if keys[pygame.K_LEFT]:
            self.angle += ROTATION_SPEED

        if keys[pygame.K_RIGHT]:
            self.angle -= ROTATION_SPEED

        radians = math.radians(self.angle)

        self.x += -math.sin(radians) * self.speed
        self.y += -math.cos(radians) * self.speed

    def draw(self, screen):

        rotated = pygame.transform.rotate(self.original_image, self.angle)
        rect = rotated.get_rect(center=(self.x, self.y))
        screen.blit(rotated, rect)