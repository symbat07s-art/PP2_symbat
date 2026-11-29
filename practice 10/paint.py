import pygame

pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)

# Drawing settings
screen.fill(WHITE)
clock = pygame.time.Clock()

color = BLACK
tool = "free"
drawing = False
start_pos = None

# Temporary surface for shape previews
temp_surface = screen.copy()

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Select drawing tools
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                tool = "free"

            if event.key == pygame.K_2:
                tool = "rectangle"

            if event.key == pygame.K_3:
                tool = "circle"

            if event.key == pygame.K_4:
                tool = "eraser"

            # Select drawing colors
            if event.key == pygame.K_r:
                color = RED

            if event.key == pygame.K_b:
                color = BLUE

            if event.key == pygame.K_g:
                color = GREEN

            if event.key == pygame.K_y:
                color = YELLOW

            if event.key == pygame.K_k:
                color = BLACK

        # Start drawing with the left mouse button
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                drawing = True
                start_pos = event.pos
                temp_surface = screen.copy()

        # Draw continuously while the mouse moves
        if event.type == pygame.MOUSEMOTION and drawing:

            if tool == "free":
                pygame.draw.line(screen, color, start_pos, event.pos, 5)
                start_pos = event.pos

            elif tool == "eraser":
                pygame.draw.line(screen, WHITE, start_pos, event.pos, 30)
                start_pos = event.pos

        # Finish drawing a shape
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and drawing:

                end_pos = event.pos

                if tool == "rectangle":
                    rect = pygame.Rect(start_pos, end_pos)
                    rect.normalize()
                    pygame.draw.rect(screen, color, rect, 3)

                elif tool == "circle":
                    radius = int(
                        ((end_pos[0] - start_pos[0]) ** 2 +
                         (end_pos[1] - start_pos[1]) ** 2) ** 0.5
                    )
                    pygame.draw.circle(screen, color, start_pos, radius, 3)

                drawing = False

    # Show a preview while drawing a rectangle or circle
    if drawing and tool in ["rectangle", "circle"]:
        screen.blit(temp_surface, (0, 0))

        current_pos = pygame.mouse.get_pos()

        if tool == "rectangle":
            rect = pygame.Rect(start_pos, current_pos)
            rect.normalize()
            pygame.draw.rect(screen, color, rect, 3)

        elif tool == "circle":
            radius = int(
                ((current_pos[0] - start_pos[0]) ** 2 +
                 (current_pos[1] - start_pos[1]) ** 2) ** 0.5
            )
            pygame.draw.circle(screen, color, start_pos, radius, 3)

    pygame.display.update()

pygame.quit()
