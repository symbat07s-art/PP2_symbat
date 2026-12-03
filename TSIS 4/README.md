# TSIS 4 - Snake Game

## Install
```bash
pip install -r requirements.txt
```

## PostgreSQL setup
1. Create a PostgreSQL database named `snake_game`.
2. Set the connection values with environment variables if they differ from the defaults:
   - `PGHOST`
   - `PGPORT`
   - `PGDATABASE`
   - `PGUSER`
   - `PGPASSWORD`
3. Run the game. The `players` and `game_sessions` tables are created automatically.

## Run
```bash
python main.py
```

## Controls
- Menu: type username, ENTER to play, L leaderboard, S settings
- Game: arrow keys to move, ESC to return to menu
- Settings: 1-4 snake color, G grid, S sound, ESC save and return
- Game over: ENTER menu, R restart, ESC quit

## Features
Weighted food, timed food, poison food, level progression, obstacles from level 3,
speed/slow/shield power-ups, PostgreSQL player history, top-10 leaderboard,
personal best display and JSON settings.
