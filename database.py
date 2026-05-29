import sqlite3
from datetime import datetime

DB_FILE = "tasks.db"

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT    NOT NULL,
                description TEXT,
                status      TEXT    NOT NULL DEFAULT 'todo',
                created_at  TEXT    NOT NULL
            )
        """)
        conn.commit()

def row_to_dict(row):
    return dict(row) if row else None

def get_all_tasks():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY id").fetchall()
    return [row_to_dict(r) for r in rows]

def get_task_by_id(task_id: int):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return row_to_dict(row)

def create_task(title: str, description: str, status: str):
    now = datetime.utcnow().isoformat()
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (title, description, status, created_at) VALUES (?, ?, ?, ?)",
            (title, description, status, now)
        )
        conn.commit()
        return get_task_by_id(cursor.lastrowid)

def update_task(task_id: int, title, description, status):
    task = get_task_by_id(task_id)
    if not task:
        return None
    new_title       = title       if title       is not None else task["title"]
    new_description = description if description is not None else task["description"]
    new_status      = status      if status      is not None else task["status"]
    with get_connection() as conn:
        conn.execute(
            "UPDATE tasks SET title=?, description=?, status=? WHERE id=?",
            (new_title, new_description, new_status, task_id)
        )
        conn.commit()
    return get_task_by_id(task_id)

def delete_task(task_id: int):
    task = get_task_by_id(task_id)
    if not task:
        return False
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
    return True
