from typing import Optional
from pydantic import BaseModel

class RecordBase(BaseModel):
    type: str
    date: str
    value1: float
    value2: Optional[float] = None
    note: Optional[str] = None

class RecordCreate(RecordBase):
    pass

class Record(RecordBase):
    id: int
    uuid: str
    timestamp: int
    diff: float
    percent: float

    class Config:
        orm_mode = True

class MemoBase(BaseModel):
    content: str
    is_todo: bool = False

class MemoCreate(MemoBase):
    pass

class MemoUpdate(BaseModel):
    content: Optional[str] = None
    is_completed: Optional[bool] = None

class Memo(MemoBase):
    id: int
    is_completed: bool
    created_at: int
    updated_at: int

    class Config:
        orm_mode = True

