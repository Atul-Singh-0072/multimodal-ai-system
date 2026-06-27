import sqlite3
import os
from itsdangerous import URLSafeTimedSerializer
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = "database/memory.db"
SECRET = os.getenv("JWT_SECRET", "ai-os-dev-secret-change-me")
TOKEN_MAX_AGE = 30 * 24 * 3600  # 30 days

serializer = URLSafeTimedSerializer(SECRET)

os.makedirs("database", exist_ok=True)


def _c():
    return sqlite3.connect(DB_PATH)


# users table
_init = _c()
_init.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password_hash TEXT,
    name TEXT,
    picture TEXT
)
''')
_init.commit()
_init.close()


def _token(uid):
    return serializer.dumps({"uid": uid})


def _user_dict(row):
    return {"id": row[0], "email": row[1], "name": row[3] or "", "picture": row[4] or ""}


def _fetch(email):
    conn = _c()
    row = conn.execute(
        "SELECT id, email, password_hash, name, picture FROM users WHERE email=?",
        (email,)
    ).fetchone()
    conn.close()
    return row


def signup(email, password, name=""):
    email = (email or "").strip().lower()
    if not email or not password:
        return None, "Email and password are required."
    if _fetch(email):
        return None, "An account with this email already exists. Please log in."
    conn = _c()
    conn.execute(
        "INSERT INTO users (email, password_hash, name, picture) VALUES (?, ?, ?, ?)",
        (email, generate_password_hash(password), name or email.split("@")[0], "")
    )
    conn.commit()
    conn.close()
    row = _fetch(email)
    return {"token": _token(row[0]), "user": _user_dict(row)}, None


def login(email, password):
    email = (email or "").strip().lower()
    row = _fetch(email)
    if not row or not row[2] or not check_password_hash(row[2], password):
        return None, "Invalid email or password."
    return {"token": _token(row[0]), "user": _user_dict(row)}, None


def oauth_login(email, name="", picture=""):
    email = (email or "").strip().lower()
    if not email:
        return None, "Email is required."
    row = _fetch(email)
    conn = _c()
    if not row:
        conn.execute(
            "INSERT INTO users (email, password_hash, name, picture) VALUES (?, ?, ?, ?)",
            (email, "", name or email.split("@")[0], picture or "")
        )
    elif name or picture:
        conn.execute(
            "UPDATE users SET name=COALESCE(NULLIF(?,''), name), "
            "picture=COALESCE(NULLIF(?,''), picture) WHERE email=?",
            (name, picture, email)
        )
    conn.commit()
    conn.close()
    row = _fetch(email)
    return {"token": _token(row[0]), "user": _user_dict(row)}, None


def user_id_from_token(token):
    if not token:
        return None
    try:
        data = serializer.loads(token, max_age=TOKEN_MAX_AGE)
        return data.get("uid")
    except Exception:
        return None
