import random
import pygame
from config import *

DIRECTIONS = {
    pygame.K_UP: (0, -CELL_SIZE),
    pygame.K_DOWN: (0, CELL_SIZE),
    pygame.K_LEFT: (-CELL_SIZE, 0),
    pygame.K_RIGHT: (CELL_SIZE, 0)
}


class SnakeGame:
    def __init__(self, settings):
        self.settings = settings
        self.reset()

    def reset(self):
        self.snake = [(300, 300), (280, 300), (260, 300)]
        self.direction = (CELL_SIZE, 0)
        self.score = 0
        self.level = 1
        self.food_eaten = 0
        self.speed = FPS
        self.game_over = False
        self.message = ""
        self.obstacles = []
        self.food = None
        self.food_weight = 1
        self.food_color = RED
        self.food_start = pygame.time.get_ticks()
        self.powerup = None
        self.powerup_start = 0
        self.powerup_type = None
        self.powerup_active_until = 0
        self.shield = False
        self.effect = ""
        self.create_food()

    def random_cell(self):
        return (random.randrange(0, WIDTH, CELL_SIZE),
                random.randrange(0, HEIGHT, CELL_SIZE))

    def free_cell(self):
        while True:
            cell = self.random_cell()
            if cell not in self.snake and cell not in self.obstacles:
                return cell

    def create_food(self):
        self.food = self.free_cell()
        self.food_start = pygame.time.get_ticks()
        if random.random() < 0.15:
            self.food_weight = -2
            self.food_color = PURPLE
        else:
            self.food_weight = random.randint(1, 3)
            self.food_color = RED if self.food_weight == 1 else ORANGE if self.food_weight == 2 else YELLOW

    def add_obstacles(self):
        count = min(5 + self.level, 18)
        safe_area = [(x, y) for x in range(240, 361, CELL_SIZE)
                     for y in range(240, 361, CELL_SIZE)]
        attempts = 0
        while len(self.obstacles) < count and attempts < 500:
            cell = self.random_cell()
            attempts += 1
            if (cell not in self.snake and cell not in safe_area
                    and cell != self.food and cell not in self.obstacles):
                self.obstacles.append(cell)

    def create_powerup(self):
        if self.powerup is None and random.random() < 0.025:
            self.powerup = self.free_cell()
            self.powerup_type = random.choice(["speed", "slow", "shield"])
            self.powerup_start = pygame.time.get_ticks()

    def activate_powerup(self):
        self.effect = self.powerup_type
        self.powerup_active_until = pygame.time.get_ticks() + 5000
        if self.effect == "shield":
            self.shield = True
        elif self.effect == "speed":
            self.speed = min(25, self.speed + 5)
        elif self.effect == "slow":
            self.speed = max(5, self.speed - 4)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in DIRECTIONS:
                new_direction = DIRECTIONS[event.key]
                if (new_direction[0] != -self.direction[0]
                        or new_direction[1] != -self.direction[1]):
                    self.direction = new_direction

    def update(self):
        if self.game_over:
            return

        now = pygame.time.get_ticks()
        if self.powerup is not None and now - self.powerup_start > 8000:
            self.powerup = None
            self.powerup_type = None

        if self.effect and now > self.powerup_active_until:
            if self.effect == "speed":
                self.speed = max(FPS, self.speed - 5)
            elif self.effect == "slow":
                self.speed = min(25, self.speed + 4)
            self.effect = ""

        head = (self.snake[0][0] + self.direction[0],
                self.snake[0][1] + self.direction[1])
        eating = head == self.food
        body = self.snake if eating else self.snake[:-1]

        collision = (head[0] < 0 or head[0] >= WIDTH or
                     head[1] < 0 or head[1] >= HEIGHT or
                     head in body or head in self.obstacles)

        if collision:
            if self.shield:
                self.shield = False
                self.effect = ""
                return
            self.game_over = True
            self.message = "Game over"
            return

        self.snake.insert(0, head)

        if eating:
            if self.food_weight == -2:
                del self.snake[-2:]
                self.score = max(0, self.score - 2)
                if len(self.snake) <= 1:
                    self.game_over = True
                    return
            else:
                self.score += self.food_weight
                self.food_eaten += 1
                if self.food_eaten % 3 == 0:
                    self.level += 1
                    self.speed += 2
                    if self.level == 3:
                        self.add_obstacles()
                    elif self.level > 3:
                        self.add_obstacles()
            self.create_food()
        else:
            self.snake.pop()

        self.create_powerup()
        if self.powerup and head == self.powerup:
            self.activate_powerup()
            self.powerup = None
            self.powerup_type = None

        if now - self.food_start > 5000:
            self.create_food()

    def draw(self, screen, font, personal_best):
        screen.fill(BLACK)
        if self.settings["grid_overlay"]:
            for x in range(0, WIDTH, CELL_SIZE):
                pygame.draw.line(screen, (35, 35, 35), (x, 0), (x, HEIGHT))
            for y in range(0, HEIGHT, CELL_SIZE):
                pygame.draw.line(screen, (35, 35, 35), (0, y), (WIDTH, y))

        for block in self.obstacles:
            pygame.draw.rect(screen, (120, 120, 120),
                             (block[0], block[1], CELL_SIZE, CELL_SIZE))
        snake_color = tuple(self.settings["snake_color"])
        for part in self.snake:
            pygame.draw.rect(screen, snake_color,
                             (part[0], part[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, self.food_color,
                         (self.food[0], self.food[1], CELL_SIZE, CELL_SIZE))

        if self.powerup:
            colors = {"speed": RED, "slow": BLUE, "shield": YELLOW}
            pygame.draw.rect(screen, colors[self.powerup_type],
                             (self.powerup[0], self.powerup[1], CELL_SIZE, CELL_SIZE))

        screen.blit(font.render("Score: " + str(self.score), True, WHITE), (10, 8))
        screen.blit(font.render("Level: " + str(self.level), True, WHITE), (230, 8))
        screen.blit(font.render("Best: " + str(personal_best), True, WHITE), (430, 8))
        remaining = max(0, 5 - (pygame.time.get_ticks() - self.food_start) // 1000)
        screen.blit(font.render("Food: " + str(self.food_weight) + "  Time: " + str(remaining),
                                True, WHITE), (10, 35))
        status = "Shield" if self.shield else self.effect.title() if self.effect else ""
        if status:
            screen.blit(font.render(status, True, YELLOW), (430, 35))
