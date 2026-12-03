import sys
import pygame
import db
from config import WIDTH, HEIGHT, BLACK, WHITE
from game import SnakeGame
from ui import GameUI
from settings_store import load_settings, save_settings, COLOR_PRESETS

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSIS 4 - Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 22)

settings = load_settings()
ui = GameUI(screen)
game = None
screen_name = "menu"
username = ""
player_id = None
personal_best = 0
database_status = "Database: not connected"
database_error = False
saved_message = ""
leaderboard_rows = []
leaderboard_error = ""
color_names = {tuple(value): name for name, value in COLOR_PRESETS.items()}
color_name = color_names.get(tuple(settings["snake_color"]), "Custom")

try:
    db.initialize_database()
    database_status = "Database: connected"
except Exception as error:
    database_status = "Database: connection failed - check database_config.py"
    database_error = True
    print("Database error:", error)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if screen_name == "menu":
            if event.type == pygame.TEXTINPUT:
                if len(username) < 30:
                    username += event.text
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    username = username[:-1]
                elif event.key == pygame.K_RETURN and username.strip():
                    try:
                        player_id = db.get_or_create_player(username.strip())
                        personal_best = db.get_personal_best(player_id)
                        game = SnakeGame(settings)
                        screen_name = "game"
                    except Exception as error:
                        database_status = "Database error: configure PostgreSQL"
                        print(error)
                elif event.key == pygame.K_l:
                    try:
                        leaderboard_rows = db.get_top_players()
                        leaderboard_error = ""
                    except Exception as error:
                        leaderboard_rows = []
                        leaderboard_error = str(error)
                    screen_name = "leaderboard"
                elif event.key == pygame.K_s:
                    screen_name = "settings"

        elif screen_name == "settings":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    save_settings(settings)
                    screen_name = "menu"
                elif event.key == pygame.K_1:
                    settings["snake_color"] = COLOR_PRESETS["Green"]
                    color_name = "Green"
                elif event.key == pygame.K_2:
                    settings["snake_color"] = COLOR_PRESETS["Blue"]
                    color_name = "Blue"
                elif event.key == pygame.K_3:
                    settings["snake_color"] = COLOR_PRESETS["Purple"]
                    color_name = "Purple"
                elif event.key == pygame.K_4:
                    settings["snake_color"] = COLOR_PRESETS["Orange"]
                    color_name = "Orange"
                elif event.key == pygame.K_g:
                    settings["grid_overlay"] = not settings["grid_overlay"]
                elif event.key == pygame.K_s:
                    settings["sound"] = not settings["sound"]

        elif screen_name == "leaderboard":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                screen_name = "menu"

        elif screen_name == "game":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                screen_name = "menu"
            else:
                game.handle_event(event)

        elif screen_name == "game_over":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    screen_name = "menu"
                elif event.key == pygame.K_r:
                    game = SnakeGame(settings)
                    screen_name = "game"
                elif event.key == pygame.K_ESCAPE:
                    running = False

    if screen_name == "menu":
        ui.draw_menu(username, database_status)
    elif screen_name == "settings":
        ui.draw_settings(settings, color_name)
    elif screen_name == "leaderboard":
        ui.draw_leaderboard(leaderboard_rows, leaderboard_error)
    elif screen_name == "game":
        game.update()
        game.draw(screen, font, personal_best)
        if game.game_over:
            try:
                db.save_session(player_id, game.score, game.level)
                personal_best = db.get_personal_best(player_id)
                saved_message = "Score saved to database"
            except Exception as error:
                saved_message = "Could not save score - check database"
                print("Save error:", error)
            screen_name = "game_over"
    elif screen_name == "game_over":
        ui.draw_game_over(username, game.score, game.level,
                          personal_best, saved_message)

    pygame.display.flip()
    clock.tick(game.speed if screen_name == "game" and game else 30)

pygame.quit()
sys.exit()
