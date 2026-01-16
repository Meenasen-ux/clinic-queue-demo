from pydantic import BaseModel

class DoctorBase(BaseModel):
    name: str

class DoctorCreate(DoctorBase):
    pass

class Doctor(DoctorBase):
    id: int
    class Config:
        orm_mode = True


class QueueEntry(BaseModel):
    id: int
    token: int
    status: str
    doctor_id: int

    class Config:
        orm_mode = True


class EventDoctor(BaseModel):
    id: int
    name: str
    serving: int | None
    next: list[int]
