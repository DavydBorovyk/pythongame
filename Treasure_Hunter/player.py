import pygame
from settings import WIDTH, HEIGHT
from entity import Entity
from mixins import Movable

class Player(Entity, Movable):
    def __init__(self, x, y):
        super().__init__(x, y, 50)

        image = pygame.image.load("assets/player.png").convert_alpha()
        self._image_original = pygame.transform.smoothscale(image, (50, 50))
        self.image = self._image_original

        self._speed = 5
        self.__health = 3
        self.facing_right = False
        self.prev_pos = self.rect.copy()

    # PROPERTY
    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value):
        if value > 0:
            self._speed = value

    def handle_input(self):
        self.prev_pos = self.rect.copy()
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.move(-self._speed, 0)
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.move(self._speed, 0)
            self.facing_right = True
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.move(0, -self._speed)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.move(0, self._speed)

        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))

    def undo_move(self):
        self.rect = self.prev_pos

    def update(self):
        self.handle_input()
        self.image = (
            pygame.transform.flip(self._image_original, True, False)
            if self.facing_right
            else self._image_original
        )

    def draw(self, surface):
        surface.blit(self.image, self.rect)

    def __repr__(self):
        return f"Player(speed={self._speed}, health={self.__health})"
