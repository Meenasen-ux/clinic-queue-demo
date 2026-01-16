import json, time
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from .crud import list_doctors, get_queue_state

def event_stream(db: Session):
    last_data = None
    while True:
        doctors = list_doctors(db)
        payload = []

        for d in doctors:
            serving, waiting = get_queue_state(db, d.id)
            payload.append({
                "id": d.id,
                "name": d.name,
                "serving": serving,
                "next": waiting[:3]
            })

        data = {"doctors": payload}

        if data != last_data:
            yield f"data: {json.dumps(data)}\n\n"
            last_data = data

        time.sleep(1)
