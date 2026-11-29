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
ORANGE = (255, 140, 0)
PURPLE = (160, 32, 240)
GRAY = (100, 100, 100)
GREEN = (0, 150, 0)

# Player
player = pygame.Rect(220, 480, 50, 80)
player_speed = 5

# Enemy
enemy = pygame.Rect(random.randint(100, 350), -100, 50, 80)
enemy_speed = 5

# Coin settings
coin = pygame.Rect(random.randint(110, 370), -300, 25, 25)
coin_speed = 5
coin_weight = 1
coin_color = YELLOW
coins = 0

# The enemy becomes faster after every 5 collected points
N = 5
speed_level = 0

# Choose a random coin weight and color
def create_coin():
    global coin_weight, coin_color

    coin.x = random.randint(110, 370)
    coin.y = -random.randint(100, 400)
    coin_weight = random.randint(1, 3)

    if coin_weight == 1:
        coin_color = YELLOW
    elif coin_weight == 2:
        coin_color = ORANGE
    else:
        coin_color = PURPLE

create_coin()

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
        create_coin()

    # Collect coin and add its weight to the score
    if player.colliderect(coin):
        old_speed_level = coins // N
        coins += coin_weight
        new_speed_level = coins // N

        # Increase enemy speed each time the score reaches another N points
        if new_speed_level > old_speed_level:
            enemy_speed += 2

        create_coin()

    # Check enemy collision
    if player.colliderect(enemy):
        running = False

    # Draw background and road
    screen.fill(GREEN)
    pygame.draw.rect(screen, GRAY, (100, 0, 300, HEIGHT))

    # Road lines
    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(screen, WHITE, (245, y, 10, 50))

    # Draw player, enemy and weighted coin
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)
    pygame.draw.ellipse(screen, coin_color, coin)

    # Show score and enemy speed
    coin_text = font.render("Coins: " + str(coins), True, WHITE)
    speed_text = font.render("Enemy speed: " + str(enemy_speed), True, WHITE)
    screen.blit(coin_text, (310, 10))
    screen.blit(speed_text, (10, 10))

    pygame.display.update()

pygame.quit()
