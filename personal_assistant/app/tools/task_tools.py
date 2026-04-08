import uuid
from ..db.config import get_connection
TASK_DB = {}

def create_task(task: str, priority: str = "medium"):
    conn = get_connection()
    task_id = str(uuid.uuid4())
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (task, priority) VALUES (%s, %s) RETURNING id", (task, priority))
    task_id = cursor.fetchone()[0]
    conn.commit()

    return {
        "status": "success",
        "task_id": task_id,
        "task": task
    }

def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, task, priority, status FROM tasks")

    rows = cursor.fetchall()

    tasks = [
        {
            "id": r[0],
            "task": r[1],
            "priority": r[2],
            "status": r[3]
        }
        for r in rows
    ]

    return {
        "status": "success",
        "tasks": tasks
    }