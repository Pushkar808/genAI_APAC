import uuid
from ..db.config import get_connection
def save_note(note: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (note) VALUES (%s) RETURNING id",
        (note,)
    )
    note_id = cursor.fetchone()[0]
    conn.commit()

    return {
        "status": "saved",
        "note_id": note_id
    }