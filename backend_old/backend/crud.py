from sqlalchemy.orm import Session
from . import models

def get_or_init_token_counter(db: Session):
    setting = db.query(models.Setting).filter_by(key="token").first()
    if not setting:
        setting = models.Setting(key="token", value="0")
        db.add(setting)
        db.commit()
        db.refresh(setting)
    return int(setting.value)

def increment_token(db: Session):
    setting = db.query(models.Setting).filter_by(key="token").first()
    setting.value = str(int(setting.value) + 1)
    db.commit()
    return int(setting.value)

def create_doctor(db: Session, name: str):
    doc = models.Doctor(name=name)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc

def delete_doctor(db: Session, doctor_id: int):
    doc = db.query(models.Doctor).filter_by(id=doctor_id).first()
    if doc:
        db.delete(doc)
        db.commit()

def list_doctors(db: Session):
    return db.query(models.Doctor).all()

def join_queue(db: Session, doctor_id: int):
    token = increment_token(db)
    entry = models.QueueEntry(token=token, doctor_id=doctor_id, status="waiting")
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry

def serve_next(db: Session, doctor_id: int):
    waiting = db.query(models.QueueEntry).filter_by(
        doctor_id=doctor_id, status="waiting"
    ).order_by(models.QueueEntry.id).first()

    serving = db.query(models.QueueEntry).filter_by(
        doctor_id=doctor_id, status="serving"
    ).first()

    if serving:
        serving.status = "done"

    if waiting:
        waiting.status = "serving"
        db.commit()
        return waiting.token

    db.commit()
    return None

def get_queue_state(db: Session, doctor_id: int):
    serving = db.query(models.QueueEntry).filter_by(
        doctor_id=doctor_id, status="serving"
    ).first()

    waiting = db.query(models.QueueEntry).filter_by(
        doctor_id=doctor_id, status="waiting"
    ).order_by(models.QueueEntry.id).all()

    return serving.token if serving else None, [w.token for w in waiting]
