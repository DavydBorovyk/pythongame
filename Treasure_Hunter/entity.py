import pygame

class Entity:
    def __init__(self, x, y, size):
        self.rect = pygame.Rect(x, y, size, size)

    def draw(self, surface, color):
        pygame.draw.rect(surface, color, self.rect)
import pygame

class Entity:
    def __init__(self, x, y, size):
        self.rect = pygame.Rect(x, y, size, size)

    def draw(self, surface, color):
        pygame.draw.rect(surface, color, self.rect)
