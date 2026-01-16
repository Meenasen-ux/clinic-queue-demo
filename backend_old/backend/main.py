from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from . import crud, models
from .events import event_stream

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency: DB session generator
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/doctor")
def add_doctor(name: str, db: Session = Depends(get_db)):
    return crud.create_doctor(db, name)


@app.delete("/doctor/{doctor_id}")
def remove_doctor(doctor_id: int, db: Session = Depends(get_db)):
    crud.delete_doctor(db, doctor_id)
    return {"status": "ok"}


@app.get("/doctors")
def get_doctors(db: Session = Depends(get_db)):
    return crud.list_doctors(db)


@app.post("/join/{doctor_id}")
def join_queue(doctor_id: int, db: Session = Depends(get_db)):
    return crud.join_queue(db, doctor_id)


@app.post("/next/{doctor_id}")
def next_patient(doctor_id: int, db: Session = Depends(get_db)):
    return {"serving": crud.serve_next(db, doctor_id)}


@app.get("/events")
def events(db: Session = Depends(get_db)):
    return StreamingResponse(event_stream(db), media_type="text/event-stream")
