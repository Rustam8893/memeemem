from database.db import cursor, conn


def add_user(telegram_id, name):
    cursor.execute(
        "INSERT OR IGNORE INTO users (telegram_id, name) VALUES (?, ?)",
        (telegram_id, name)
    )
    conn.commit()


def get_user(telegram_id):
    cursor.execute(
        "SELECT id FROM users WHERE telegram_id=?",
        (telegram_id,)
    )
    return cursor.fetchone()


def add_expense(user_id, category_id, amount, desc):
    cursor.execute("""
        INSERT INTO expenses (user_id, category_id, amount, description)
        VALUES (?, ?, ?, ?)
    """, (user_id, category_id, amount, desc))
    conn.commit()


def get_today_expenses(user_id):
    cursor.execute("""
        SELECT e.id, c.emoji, c.name, e.amount, e.description
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        WHERE e.user_id=? AND date(e.created_at)=date('now')
    """, (user_id,))
    return cursor.fetchall()