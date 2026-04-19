import sqlite3

conn = sqlite3.connect("budget.db")
cursor = conn.cursor()


def init_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        telegram_id INTEGER UNIQUE,
        name TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY,
        name TEXT,
        emoji TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        category_id INTEGER,
        amount INTEGER,
        description TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()


def seed_categories():
    DEFAULT_CATEGORIES = [
        ("Ovqat", "🍔"),
        ("Transport", "🚌"),
        ("Uy", "🏠"),
        ("Sog'liq", "💊"),
        ("Ko'ngil ochar", "🎮"),
        ("Ta'lim", "📚"),
        ("Kiyim", "👗"),
        ("Boshqa", "📦"),
    ]

    cursor.execute("SELECT COUNT(*) FROM categories")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO categories (name, emoji) VALUES (?, ?)",
            DEFAULT_CATEGORIES
        )
        conn.commit()