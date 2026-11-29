import pygame
import random
import sys

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
ORANGE = (255, 140, 0)
PURPLE = (160, 32, 240)
WHITE = (255, 255, 255)

# Starting snake
snake = [(300, 300), (280, 300), (260, 300)]
direction = (CELL_SIZE, 0)

# Game information
score = 0
level = 1
food_eaten = 0
speed = 10

# Food settings
food_weight = 1
food_color = RED
food_lifetime = 5000

# Create food at a random position that is not inside the snake
def create_food():
    global food_weight, food_color, food_start_time

    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)

        if (x, y) not in snake:
            break

    food_weight = random.randint(1, 3)

    # Different food weights have different colors
    if food_weight == 1:
        food_color = RED
    elif food_weight == 2:
        food_color = ORANGE
    else:
        food_color = PURPLE

    food_start_time = pygame.time.get_ticks()
    return (x, y)

food = create_food()

running = True
game_over = False

while running:
    # Handle events and keyboard controls
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                direction = (0, -CELL_SIZE)
            elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                direction = (0, CELL_SIZE)
            elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                direction = (-CELL_SIZE, 0)
            elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                direction = (CELL_SIZE, 0)

    if not running:
        break

    if not game_over:
        # Calculate the new head position
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]
        new_head = (head_x, head_y)

        # Check whether the snake eats the food
        eating = new_head == food
        body_to_check = snake if eating else snake[:-1]

        # Check wall and body collisions
        if (head_x < 0 or head_x >= WIDTH or
                head_y < 0 or head_y >= HEIGHT or
                new_head in body_to_check):
            game_over = True
        else:
            snake.insert(0, new_head)

            if eating:
                # Add the food's weight to the score
                score += food_weight
                food_eaten += 1

                # Increase level and speed every 3 foods
                if food_eaten % 3 == 0:
                    level += 1
                    speed += 2

                food = create_food()
            else:
                # Remove the last body part when no food was eaten
                snake.pop()

        # Food disappears after 5 seconds
        if pygame.time.get_ticks() - food_start_time > food_lifetime:
            food = create_food()

    # Draw the game
    screen.fill(BLACK)

    for part in snake:
        pygame.draw.rect(screen, GREEN,
                         (part[0], part[1], CELL_SIZE, CELL_SIZE))

    pygame.draw.rect(screen, food_color,
                     (food[0], food[1], CELL_SIZE, CELL_SIZE))

    # Show score, level and food timer
    score_text = font.render("Score: " + str(score), True, WHITE)
    level_text = font.render("Level: " + str(level), True, WHITE)

    remaining_time = max(
        0, 5 - (pygame.time.get_ticks() - food_start_time) // 1000
    )
    food_text = font.render(
        "Food: " + str(food_weight) + "  Time: " + str(remaining_time),
        True, WHITE
    )

    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (450, 10))
    screen.blit(food_text, (10, 40))

    if game_over:
        message = font.render("GAME OVER", True, RED)
        screen.blit(message, (220, 280))

    pygame.display.update()
    clock.tick(speed)

pygame.quit()
sys.exit()
