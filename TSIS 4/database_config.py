"""Local PostgreSQL connection settings for TSIS 4."""

import os

DB_CONFIG = {
    "host": os.getenv("PGHOST", "localhost"),
    "port": int(os.getenv("PGPORT", "5432")),
    "dbname": os.getenv("PGDATABASE", "snake_game"),
    "user": os.getenv("PGUSER", "postgres"),
    "password": os.getenv("PGPASSWORD", "YOUR_POSTGRES_PASSWORD"),
}
