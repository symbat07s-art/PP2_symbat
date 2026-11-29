import pygame
import math

pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)

# Starting settings
screen.fill(WHITE)
color = BLACK
tool = "free"
start_pos = None
drawing = False

# Draw the selected shape on a surface
def draw_shape(surface, shape, start, end, draw_color):

    if shape == "rectangle":
        rect = pygame.Rect(start, end)
        rect.normalize()
        pygame.draw.rect(surface, draw_color, rect, 3)

    elif shape == "circle":
        radius = int(math.dist(start, end))
        pygame.draw.circle(surface, draw_color, start, radius, 3)

    elif shape == "square":
        dx = end[0] - start[0]
        dy = end[1] - start[1]
        side = min(abs(dx), abs(dy))

        x = start[0] if dx >= 0 else start[0] - side
        y = start[1] if dy >= 0 else start[1] - side

        pygame.draw.rect(surface, draw_color, (x, y, side, side), 3)

    elif shape == "right_triangle":
        points = [start, (end[0], start[1]), end]
        pygame.draw.polygon(surface, draw_color, points, 3)

    elif shape == "equilateral_triangle":
        side = abs(end[0] - start[0])
        height = int(side * math.sqrt(3) / 2)

        left_x = min(start[0], end[0])
        right_x = max(start[0], end[0])

        if end[1] < start[1]:
            top_y = end[1]
            bottom_y = top_y + height
        else:
            bottom_y = end[1]
            top_y = bottom_y - height

        points = [
            ((left_x + right_x) // 2, top_y),
            (left_x, bottom_y),
            (right_x, bottom_y)
        ]
        pygame.draw.polygon(surface, draw_color, points, 3)

    elif shape == "rhombus":
        left = min(start[0], end[0])
        right = max(start[0], end[0])
        top = min(start[1], end[1])
        bottom = max(start[1], end[1])

        points = [
            ((left + right) // 2, top),
            (right, (top + bottom) // 2),
            ((left + right) // 2, bottom),
            (left, (top + bottom) // 2)
        ]
        pygame.draw.polygon(surface, draw_color, points, 3)


running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Select tools and colors
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                tool = "free"
            elif event.key == pygame.K_2:
                tool = "rectangle"
            elif event.key == pygame.K_3:
                tool = "circle"
            elif event.key == pygame.K_4:
                tool = "eraser"
            elif event.key == pygame.K_5:
                tool = "square"
            elif event.key == pygame.K_6:
                tool = "right_triangle"
            elif event.key == pygame.K_7:
                tool = "equilateral_triangle"
            elif event.key == pygame.K_8:
                tool = "rhombus"

            elif event.key == pygame.K_r:
                color = RED
            elif event.key == pygame.K_b:
                color = BLUE
            elif event.key == pygame.K_g:
                color = GREEN
            elif event.key == pygame.K_y:
                color = YELLOW
            elif event.key == pygame.K_k:
                color = BLACK

            elif event.key == pygame.K_c:
                screen.fill(WHITE)

        # Start drawing with the left mouse button
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            start_pos = event.pos
            drawing = True
            base_surface = screen.copy()

        # Free drawing and eraser follow the mouse
        if event.type == pygame.MOUSEMOTION and drawing:

            if tool == "free":
                pygame.draw.line(screen, color, start_pos, event.pos, 3)
                start_pos = event.pos

            elif tool == "eraser":
                pygame.draw.line(screen, WHITE, start_pos, event.pos, 30)
                start_pos = event.pos

        # Save one final shape when the mouse button is released
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1 and drawing:

            if tool not in ["free", "eraser"]:
                draw_shape(screen, tool, start_pos, event.pos, color)

            drawing = False

    # Show a live preview without leaving repeated shapes behind
    if drawing and tool not in ["free", "eraser"]:
        screen.blit(base_surface, (0, 0))
        draw_shape(screen, tool, start_pos, pygame.mouse.get_pos(), color)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
