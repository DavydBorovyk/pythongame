import pygame
from utils.exceptions import AssetLoadError


class Entity(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path):
        super().__init__()
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
        except Exception as e:
            raise AssetLoadError(f"Cannot load {image_path}") from e

        self.rect = self.image.get_rect(topleft=(x, y))

    def __repr__(self):
        return f"{self.__class__.__name__}({self.rect.x}, {self.rect.y})"
