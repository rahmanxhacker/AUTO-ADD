import sqlite3
from datetime import datetime, timedelta
from config import DB_PATH


def connect():
    return sqlite3.connect(DB_PATH)


def init_db():
    with connect() as con:
        cur = con.cursor()

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                is_banned INTEGER DEFAULT 0
            )
            """
        )

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS subscriptions (
                user_id INTEGER PRIMARY KEY,
                plan_name TEXT,
                price REAL,
                expiry_date TEXT,
                is_active INTEGER DEFAULT 1
            )
            """
        )

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS settings (
                user_id INTEGER PRIMARY KEY,
                api_id TEXT,
                api_hash TEXT,
                phone TEXT,
                source_groups TEXT,
                target_group TEXT,
                delay_seconds INTEGER DEFAULT 20,
                transfer_mode TEXT DEFAULT 'mixed'
            )
            """
        )

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                plan_key TEXT,
                method_key TEXT,
                screenshot_file_id TEXT,
                status TEXT DEFAULT 'pending',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def add_subscription(user_id, plan_name, price, days):
    expiry = (datetime.utcnow() + timedelta(days=days)).isoformat()
    with connect() as con:
        con.execute(
            """
            INSERT OR REPLACE INTO subscriptions
            (user_id, plan_name, price, expiry_date, is_active)
            VALUES (?, ?, ?, ?, 1)
            """,
            (user_id, plan_name, price, expiry),
        )


def has_active_subscription(user_id):
    with connect() as con:
        row = con.execute(
            "SELECT expiry_date, is_active FROM subscriptions WHERE user_id=?",
            (user_id,),
        ).fetchone()

    if not row:
        return False

    expiry_date, is_active = row
    if not is_active:
        return False

    return datetime.utcnow() < datetime.fromisoformat(expiry_date)


def get_subscription(user_id):
    with connect() as con:
        return con.execute(
            "SELECT plan_name, price, expiry_date FROM subscriptions WHERE user_id=?",
            (user_id,),
        ).fetchone()


def save_setting(user_id, key, value):
    with connect() as con:
        con.execute("INSERT OR IGNORE INTO settings (user_id) VALUES (?)", (user_id,))
        con.execute(f"UPDATE settings SET {key}=? WHERE user_id=?", (value, user_id))


def get_settings(user_id):
    with connect() as con:
        row = con.execute(
            """
            SELECT api_id, api_hash, phone, source_groups,
                   target_group, delay_seconds, transfer_mode
            FROM settings WHERE user_id=?
            """,
            (user_id,),
        ).fetchone()

    if not row:
        return None

    return {
        "api_id": row[0],
        "api_hash": row[1],
        "phone": row[2],
        "source_groups": row[3] or "",
        "target_group": row[4],
        "delay_seconds": row[5],
        "transfer_mode": row[6],
    }