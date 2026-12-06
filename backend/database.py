import sqlite3

from contextlib import closing
from backend.config import DB_PATH


def get_connection():

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():

    with closing(get_connection()) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_type TEXT NOT NULL,
                user_input TEXT NOT NULL,
                tone TEXT NOT NULL,
                output TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


def save_task(task_type, user_input, tone, output):

    with closing(get_connection()) as conn:

        cursor = conn.execute("""
            INSERT INTO tasks
            (task_type, user_input, tone, output)
            VALUES (?, ?, ?, ?)
        """, (task_type, user_input, tone, output))

        conn.commit()

        return cursor.lastrowid


def get_history():

    with closing(get_connection()) as conn:

        rows = conn.execute("""
            SELECT * FROM tasks
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_stats():

    with closing(get_connection()) as conn:

        row = conn.execute("""
            SELECT
                COUNT(*) AS total,
                COUNT(CASE WHEN task_type = 'email'
                      THEN 1 END) AS emails,
                COUNT(CASE WHEN task_type = 'summary'
                      THEN 1 END) AS summaries,
                COUNT(CASE WHEN task_type = 'actions'
                      THEN 1 END) AS actions
            FROM tasks
        """).fetchone()

        return dict(row)


def delete_task(task_id):

    with closing(get_connection()) as conn:

        cursor = conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        conn.commit()

        return cursor.rowcount > 0