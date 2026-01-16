from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
import time
from fastapi.responses import StreamingResponse
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

queue = []
current = 0
token_counter = 0

@app.post("/join")
def join_queue():
    global token_counter
    token_counter += 1
    queue.append(token_counter)
    return {"token": token_counter}

@app.get("/status/{token}")
def status(token: int):
    ahead = queue.index(token) if token in queue else 0
    return {"ahead": ahead, "current": current}

@app.post("/next")
def next_patient():
    global current
    if queue:
        current = queue.pop(0)
    return {"current": current}


@app.get("/events")
def events():
    def event_stream():
        last_data = None
        while True:
            data = {"queue": queue, "current": current}
            if data != last_data:
                yield f"data: {json.dumps(data)}\n\n"
                last_data = data
            time.sleep(1)
    return StreamingResponse(event_stream(), media_type="text/event-stream")
@app.post("/reset")
def reset_queue():
    global queue, current, token_counter
    queue = []
    current = 0
    token_counter = 0
    return {"status": "reset"}
