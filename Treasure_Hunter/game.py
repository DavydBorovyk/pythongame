import pygame
import random
from player import Player
from settings import *
from level import load_level

LEVELS = [
    "level1.txt",
    "level2.txt",
    "level3.txt",
    "level4.txt",
    "level5.txt"
]


class Monster:
    def __init__(self, rect):
        self.grid_x = rect.x // CELL_SIZE
        self.grid_y = rect.y // CELL_SIZE

        self.rect = pygame.Rect(
            self.grid_x * CELL_SIZE,
            self.grid_y * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        image = pygame.image.load("assets/monster.png").convert_alpha()
        self.image_original = pygame.transform.smoothscale(image, (CELL_SIZE, CELL_SIZE))
        self.image = self.image_original

        self.move_delay = 25
        self.timer = 0
        self.facing_right = True

    def update(self, player, walls):
        self.timer += 1
        if self.timer < self.move_delay:
            return
        self.timer = 0

        player_x = player.rect.x // CELL_SIZE
        player_y = player.rect.y // CELL_SIZE

        directions = []

        if player_x > self.grid_x:
            directions.append((1, 0))
        if player_x < self.grid_x:
            directions.append((-1, 0))
        if player_y > self.grid_y:
            directions.append((0, 1))
        if player_y < self.grid_y:
            directions.append((0, -1))

        random.shuffle(directions)

        moved = False
        for dx, dy in directions:
            if not self._hit_wall(dx, dy, walls):
                self.grid_x += dx
                self.grid_y += dy
                self.facing_right = dx >= 0
                moved = True
                break

        if not moved:
            self.random_move(walls)

        self.rect.topleft = (
            self.grid_x * CELL_SIZE,
            self.grid_y * CELL_SIZE
        )

        # оновлення спрайта
        self.image = (
            self.image_original
            if self.facing_right
            else pygame.transform.flip(self.image_original, True, False)
        )

    def random_move(self, walls):
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        random.shuffle(directions)

        for dx, dy in directions:
            if not self._hit_wall(dx, dy, walls):
                self.grid_x += dx
                self.grid_y += dy
                self.facing_right = dx >= 0
                return

    def _hit_wall(self, dx, dy, walls):
        test_rect = pygame.Rect(
            (self.grid_x + dx) * CELL_SIZE,
            (self.grid_y + dy) * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )
        return any(test_rect.colliderect(wall) for wall in walls)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.level_index = 0
        self.state = "playing"
        self.setup_game()

    def setup_game(self):
        self.background = pygame.transform.smoothscale(
            pygame.image.load("assets/background.png").convert(),
            (WIDTH, HEIGHT)
        )

        self.treasure_img = pygame.transform.smoothscale(
            pygame.image.load("assets/treasure.png").convert_alpha(),
            (40, 40)
        )

        self.trap_img = pygame.transform.smoothscale(
            pygame.image.load("assets/trap.png").convert_alpha(),
            (45, 45)
        )

        self.font = pygame.font.SysFont("Arial", 28)

        self.level_matrix = load_level(LEVELS[self.level_index])

        self.walls = []
        self.treasures = []
        self.traps = []
        self.monsters = []

        player_start = None

        for y, row in enumerate(self.level_matrix):
            for x, cell in enumerate(row):
                rect = pygame.Rect(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                if cell == 1:
                    self.walls.append(rect)
                elif cell == 2:
                    self.treasures.append(rect)
                elif cell == 3:
                    self.traps.append(rect)
                elif cell == 4:
                    player_start = rect.topleft
                elif cell == 5:
                    self.monsters.append(Monster(rect))

        if player_start is None:
            player_start = (70, 70)

        self.player = Player(*player_start)
        self.score = 0

    def reset_level(self):
        self.setup_game()
        self.state = "playing"

    def update(self):
        if self.state != "playing":
            return

        self.player.update()

        for monster in self.monsters:
            monster.update(self.player, self.walls)
            if monster.rect.colliderect(self.player.rect):
                self.state = "lose"

        for wall in self.walls:
            if self.player.rect.colliderect(wall):
                self.player.undo_move()
                break

        for treasure in self.treasures[:]:
            if self.player.rect.colliderect(treasure):
                self.treasures.remove(treasure)
                self.score += 1

        for trap in self.traps:
            if self.player.rect.colliderect(trap):
                self.state = "lose"

        if not self.treasures:
            self.level_index += 1
            if self.level_index < len(LEVELS):
                self.setup_game()
            else:
                self.state = "win"

    def draw_text(self, text, x, y, color=(255, 255, 255)):
        self.screen.blit(self.font.render(text, True, color), (x, y))

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        for wall in self.walls:
            pygame.draw.rect(self.screen, (80, 80, 80), wall)

        for treasure in self.treasures:
            self.screen.blit(self.treasure_img, treasure)

        for trap in self.traps:
            self.screen.blit(self.trap_img, trap)

        for monster in self.monsters:
            monster.draw(self.screen)

        self.player.draw(self.screen)

        self.draw_text(f"Level: {self.level_index + 1}", 10, 10)
        self.draw_text(f"Score: {self.score}", 10, 40)

        if self.state == "lose":
            self.draw_text("YOU LOSE", 320, 250, (255, 0, 0))
            self.draw_text("Press R to restart level", 230, 300)

        elif self.state == "win":
            self.draw_text("YOU WIN", 330, 280, (0, 255, 0))
