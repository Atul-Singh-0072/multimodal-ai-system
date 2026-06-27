import sqlite3
import os

DB_PATH = "database/memory.db"

os.makedirs("database", exist_ok=True)


def _connect():
    return sqlite3.connect(DB_PATH)


# Create table + migrate (add user_id column if missing)
_init = _connect()
_init.execute('''
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    ai_response TEXT
)
''')
_cols = [r[1] for r in _init.execute("PRAGMA table_info(chats)").fetchall()]
if "user_id" not in _cols:
    _init.execute("ALTER TABLE chats ADD COLUMN user_id INTEGER")
_init.commit()
_init.close()


def save_chat(user_message, ai_response, user_id=None):
    conn = _connect()
    conn.execute(
        "INSERT INTO chats (user_message, ai_response, user_id) VALUES (?, ?, ?)",
        (user_message, ai_response, user_id)
    )
    conn.commit()
    conn.close()


def get_history(user_id=None):
    conn = _connect()
    if user_id is None:
        rows = conn.execute(
            "SELECT id, user_message, ai_response FROM chats WHERE user_id IS NULL ORDER BY id"
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT id, user_message, ai_response FROM chats WHERE user_id=? ORDER BY id",
            (user_id,)
        ).fetchall()
    conn.close()
    return [
        {"id": r[0], "user_message": r[1], "ai_response": r[2]}
        for r in rows
    ]


def clear_history(user_id=None):
    conn = _connect()
    if user_id is None:
        conn.execute("DELETE FROM chats WHERE user_id IS NULL")
    else:
        conn.execute("DELETE FROM chats WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()
