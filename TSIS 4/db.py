import psycopg2
from database_config import DB_CONFIG


def connect():
    return psycopg2.connect(**DB_CONFIG)


def initialize_database():
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id SERIAL PRIMARY KEY,
            username VARCHAR(30) UNIQUE NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS game_sessions (
            id SERIAL PRIMARY KEY,
            player_id INTEGER REFERENCES players(id) ON DELETE CASCADE,
            score INTEGER NOT NULL,
            level INTEGER NOT NULL,
            played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    cursor.close()
    connection.close()


def get_or_create_player(username):
    connection = connect()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO players (username) VALUES (%s) "
        "ON CONFLICT (username) DO NOTHING",
        (username,)
    )
    cursor.execute("SELECT id FROM players WHERE username = %s", (username,))
    player_id = cursor.fetchone()[0]
    connection.commit()
    cursor.close()
    connection.close()
    return player_id


def save_session(player_id, score, level):
    connection = connect()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO game_sessions (player_id, score, level) "
        "VALUES (%s, %s, %s)",
        (player_id, score, level)
    )
    connection.commit()
    cursor.close()
    connection.close()


def get_personal_best(player_id):
    connection = connect()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT COALESCE(MAX(score), 0) FROM game_sessions WHERE player_id = %s",
        (player_id,)
    )
    best = cursor.fetchone()[0]
    cursor.close()
    connection.close()
    return best


def get_top_players():
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT p.username, MAX(s.score) AS best_score
        FROM players p
        JOIN game_sessions s ON p.id = s.player_id
        GROUP BY p.id, p.username
        ORDER BY best_score DESC, p.username
        LIMIT 10
    """)
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows
