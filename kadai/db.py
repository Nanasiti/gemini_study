import sqlite3

DB_PATH = "tsundere_chat.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    conn.close()


def save_message(role, content):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO messages (role, content) VALUES (?, ?);",
        (role, content)
    )
    conn.commit()
    conn.close()


def load_recent_history(limit=10):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        SELECT role, content FROM messages
        ORDER BY id DESC LIMIT ?;
    """, (limit,))
    rows = cur.fetchall()
    conn.close()
    return rows[::-1]  # 古い順に並び替え
