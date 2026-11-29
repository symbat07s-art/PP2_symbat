
import pygame
import random

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Snake settings
SIZE = 20
snake = [(300, 300), (280, 300), (260, 300)]
direction = "RIGHT"

# Food position
food = (random.randrange(0, WIDTH, SIZE),
        random.randrange(0, HEIGHT, SIZE))

# Score and level
score = 0
level = 1
speed = 10

running = True

while running:
    clock.tick(speed)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP] and direction != "DOWN":
        direction = "UP"
    if keys[pygame.K_DOWN] and direction != "UP":
        direction = "DOWN"
    if keys[pygame.K_LEFT] and direction != "RIGHT":
        direction = "LEFT"
    if keys[pygame.K_RIGHT] and direction != "LEFT":
        direction = "RIGHT"

    # Get current head position
    x, y = snake[0]

    # Move the head
    if direction == "UP":
        y -= SIZE
    elif direction == "DOWN":
        y += SIZE
    elif direction == "LEFT":
        x -= SIZE
    elif direction == "RIGHT":
        x += SIZE

    new_head = (x, y)

    # Check wall collision
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
        running = False

    # Check body collision
    eating = new_head == food

    body_to_check = snake if eating else snake[:-1]

    if new_head in body_to_check:
        running = False

    if not running:
        break

    # Add new head
    snake.insert(0, new_head)

    # Check food collision
    if eating:
        score += 1

        # Increase level after every 3 foods
        new_level = score // 3 + 1

        if new_level > level:
            level = new_level
            speed += 3

        # Generate new food position
        while True:
            new_food = (
                random.randrange(0, WIDTH, SIZE),
                random.randrange(0, HEIGHT, SIZE)
            )

            if new_food not in snake:
                food = new_food
                break

    else:
        # Remove last body part
        snake.pop()

    # Draw background
    screen.fill(BLACK)

    # Draw snake
    for part in snake:
        pygame.draw.rect(screen, GREEN, (part[0], part[1], SIZE, SIZE))

    # Draw food
    pygame.draw.rect(screen, RED, (food[0], food[1], SIZE, SIZE))

    # Show score and level
    score_text = font.render("Score: " + str(score), True, WHITE)
    level_text = font.render("Level: " + str(level), True, WHITE)

    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (450, 10))

    pygame.display.update()

# Game over screen
screen.fill(BLACK)

game_over = font.render("GAME OVER", True, RED)
final_score = font.render("Score: " + str(score), True, WHITE)

screen.blit(game_over, (220, 250))
screen.blit(final_score, (240, 300))

pygame.display.update()
pygame.time.wait(2000)

pygame.quit()
