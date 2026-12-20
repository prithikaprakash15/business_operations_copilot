
import sqlite3

DB_NAME = "tasks.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            owner TEXT NOT NULL,
            priority TEXT NOT NULL,
            due_date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_task(title, owner, priority, due_date, status):
    connection = get_connection()

    connection.execute(
        """INSERT INTO tasks
        (title, owner, priority, due_date, status)
        VALUES (?, ?, ?, ?, ?)""",
        (title, owner, priority, due_date, status)
    )

    connection.commit()
    connection.close()


def get_tasks():
    connection = get_connection()
    cursor = connection.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    )
    tasks = cursor.fetchall()
    connection.close()

    return tasks
