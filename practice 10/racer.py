
import pygame
import random

pygame.init()

# Screen settings
WIDTH = 500
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 0, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 220, 0)
GRAY = (100, 100, 100)
GREEN = (0, 150, 0)

# Player
player = pygame.Rect(220, 480, 50, 80)
player_speed = 5

# Enemy
enemy = pygame.Rect(random.randint(100, 350), -100, 50, 80)
enemy_speed = 5

# Coin
coin = pygame.Rect(random.randint(110, 370), -300, 25, 25)
coin_speed = 5
coins = 0

running = True

while running:
    clock.tick(60)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.left > 100:
        player.x -= player_speed

    if keys[pygame.K_RIGHT] and player.right < 400:
        player.x += player_speed

    if keys[pygame.K_UP] and player.top > 0:
        player.y -= player_speed

    if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
        player.y += player_speed

    # Move enemy
    enemy.y += enemy_speed

    if enemy.top > HEIGHT:
        enemy.y = -100
        enemy.x = random.randint(110, 340)

    # Move coin
    coin.y += coin_speed

    if coin.top > HEIGHT:
        coin.y = -random.randint(100, 400)
        coin.x = random.randint(110, 370)

    # Collect coin
    if player.colliderect(coin):
        coins += 1
        coin.y = -random.randint(100, 400)
        coin.x = random.randint(110, 370)

    # Check enemy collision
    if player.colliderect(enemy):
        running = False

    # Draw background
    screen.fill(GREEN)

    # Road
    pygame.draw.rect(screen, GRAY, (100, 0, 300, HEIGHT))

    # Road lines
    for y in range(0, HEIGHT, 100):
        pygame.draw.rect( screen, WHITE, (245, y, 10, 50))

    # Draw player, enemy and coin
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)
    pygame.draw.ellipse(screen, YELLOW, coin)

    # Coin counter (top right)
    coin_text = font.render("Coins: " + str(coins), True, WHITE)
    screen.blit(coin_text, (350, 10))

    pygame.display.update()

pygame.quit()
