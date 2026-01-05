import pygame
import random
from settings import CELL_SIZE


class Monster:
    def __init__(self, rect: pygame.Rect):
        # позиція у клітинках
        self.grid_x = rect.x // CELL_SIZE
        self.grid_y = rect.y // CELL_SIZE

        self.rect = pygame.Rect(
            self.grid_x * CELL_SIZE,
            self.grid_y * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        image = pygame.image.load("assets/monster.png").convert_alpha()
        self.image = pygame.transform.smoothscale(image, (CELL_SIZE, CELL_SIZE))

        self.move_delay = 30  # кадрів між кроками
        self.timer = 0

    def update(self, player, walls):
        self.timer += 1
        if self.timer < self.move_delay:
            return
        self.timer = 0

        player_x = player.rect.x // CELL_SIZE
        player_y = player.rect.y // CELL_SIZE

        dx = 0
        dy = 0

        if player_x > self.grid_x:
            dx = 1
        elif player_x < self.grid_x:
            dx = -1

        if player_y > self.grid_y:
            dy = 1
        elif player_y < self.grid_y:
            dy = -1

        # пробуємо рух по X
        if dx != 0 and not self._will_hit_wall(dx, 0, walls):
            self.grid_x += dx
        # інакше по Y
        elif dy != 0 and not self._will_hit_wall(0, dy, walls):
            self.grid_y += dy
        else:
            self.random_move(walls)

        self.rect.topleft = (
            self.grid_x * CELL_SIZE,
            self.grid_y * CELL_SIZE
        )

    def random_move(self, walls):
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        random.shuffle(directions)

        for dx, dy in directions:
            if not self._will_hit_wall(dx, dy, walls):
                self.grid_x += dx
                self.grid_y += dy
                return

    def _will_hit_wall(self, dx, dy, walls):
        test_rect = pygame.Rect(
            (self.grid_x + dx) * CELL_SIZE,
            (self.grid_y + dy) * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )
        return any(test_rect.colliderect(wall) for wall in walls)

    def draw(self, surface):
        surface.blit(self.image, self.rect)
