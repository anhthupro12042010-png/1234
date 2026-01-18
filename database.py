import sqlite3

DB_NAME = "data.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            points INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()

def add_points(username, points):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute(
        "INSERT OR IGNORE INTO users (username, points) VALUES (?, 0)",
        (username,)
    )
    c.execute(
        "UPDATE users SET points = points + ? WHERE username = ?",
        (points, username)
    )

    conn.commit()
    conn.close()

def get_points(username):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute(
        "SELECT points FROM users WHERE username = ?",
        (username,)
    )
    row = c.fetchone()
    conn.close()

    return row[0] if row else 0




