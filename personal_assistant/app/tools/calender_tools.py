import uuid

CALENDAR_DB = {}

def schedule_event(title: str, time: str, duration: str = "1h"):
    event_id = str(uuid.uuid4())

    CALENDAR_DB[event_id] = {
        "title": title,
        "time": time,
        "duration": duration
    }

    return {
        "status": "scheduled",
        "event_id": event_id,
        "event": CALENDAR_DB[event_id]
    }
