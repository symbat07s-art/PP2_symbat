import pygame
from config import WIDTH, HEIGHT, WHITE, BLACK, GREEN, RED, BLUE, ORANGE


class GameUI:
    def __init__(self, screen):
        self.screen = screen
        self.title = pygame.font.SysFont("Arial", 42, bold=True)
        self.font = pygame.font.SysFont("Arial", 25)
        self.small = pygame.font.SysFont("Arial", 19)

    def text(self, value, y, font=None, color=WHITE):
        image = (font or self.font).render(value, True, color)
        self.screen.blit(image, (WIDTH // 2 - image.get_width() // 2, y))

    def draw_menu(self, username, database_status):
        self.screen.fill(BLACK)
        self.text("SNAKE GAME", 90, self.title, GREEN)
        self.text("Username: " + (username or "_"), 190)
        self.text("Type your name, then press ENTER", 235, self.small)
        self.text("ENTER - Start    L - Leaderboard    S - Settings", 300, self.small)
        self.text(database_status, 390, self.small, ORANGE)

    def draw_settings(self, settings, color_name):
        self.screen.fill(BLACK)
        self.text("SETTINGS", 85, self.title, GREEN)
        self.text("1 - Green   2 - Blue   3 - Purple   4 - Orange", 190, self.small)
        self.text("Current color: " + color_name, 240)
        self.text("G - Toggle grid: " + str(settings["grid_overlay"]), 300)
        self.text("S - Toggle sound: " + str(settings["sound"]), 345)
        self.text("ESC - Back", 430, self.small)

    def draw_leaderboard(self, rows, error=""):
        self.screen.fill(BLACK)
        self.text("TOP 10 LEADERBOARD", 55, self.title, GREEN)
        if error:
            self.text("Database unavailable", 140, self.small, RED)
        elif not rows:
            self.text("No scores yet", 160)
        else:
            for index, row in enumerate(rows[:10]):
                self.text(str(index + 1) + ". " + row[0] + "  -  " + str(row[1]),
                          125 + index * 35, self.small)
        self.text("ESC - Back", 540, self.small)

    def draw_game_over(self, username, score, level, best, saved):
        self.screen.fill(BLACK)
        self.text("GAME OVER", 100, self.title, RED)
        self.text("Player: " + username, 190)
        self.text("Score: " + str(score) + "   Level: " + str(level), 240)
        self.text("Personal best: " + str(best), 290)
        self.text(saved, 360, self.small, ORANGE)
        self.text("ENTER - Menu    R - Restart    ESC - Quit", 450, self.small)
