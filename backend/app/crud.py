from sqlalchemy.orm import Session
from sqlalchemy import desc
import uuid
import time
from typing import Optional
from . import models, schemas

def get_records(db: Session, type: str, limit: int = 7):
    return db.query(models.Record).filter(models.Record.type == type).order_by(models.Record.timestamp.asc()).limit(limit).all()

def get_latest_record(db: Session, type: str):
    return db.query(models.Record).filter(models.Record.type == type).order_by(models.Record.timestamp.desc()).first()

def create_record(db: Session, record: schemas.RecordCreate):
    # Find baseline: Last record from a previous date (strictly < record.date)
    # acts like "Previous Close" in stock logic
    last_record = db.query(models.Record).filter(
        models.Record.type == record.type,
        models.Record.date < record.date
    ).order_by(models.Record.date.desc(), models.Record.timestamp.desc()).first()
    
    diff = 0.0
    percent = 0.0
    
    if last_record:
        current_val = record.value1
        baseline_val = last_record.value1
        
        diff = current_val - baseline_val
        if baseline_val != 0:
            percent = (diff / baseline_val) * 100
            
    db_record = models.Record(
        uuid=str(uuid.uuid4()),
        timestamp=int(time.time() * 1000),
        type=record.type,
        date=record.date,
        value1=record.value1,
        value2=record.value2,
        note=record.note,
        diff=diff,
        percent=percent
    )
    
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def get_memos(db: Session, type: Optional[str] = None, status: Optional[str] = None):
    query = db.query(models.Memo)
    if type == "todo":
        query = query.filter(models.Memo.is_todo == True)
    elif type == "note":
        query = query.filter(models.Memo.is_todo == False)
    
    if status == "completed":
        query = query.filter(models.Memo.is_completed == True)
    elif status == "pending":
        query = query.filter(models.Memo.is_completed == False)
        
    return query.order_by(models.Memo.created_at.desc()).all()

def create_memo(db: Session, memo: schemas.MemoCreate):
    timestamp = int(time.time() * 1000)
    db_memo = models.Memo(
        content=memo.content,
        is_todo=memo.is_todo,
        is_completed=False,
        created_at=timestamp,
        updated_at=timestamp
    )
    db.add(db_memo)
    db.commit()
    db.refresh(db_memo)
    return db_memo

def update_memo(db: Session, memo_id: int, memo: schemas.MemoUpdate):
    db_memo = db.query(models.Memo).filter(models.Memo.id == memo_id).first()
    if not db_memo:
        return None
    
    if memo.content is not None:
        db_memo.content = memo.content
    if memo.is_completed is not None:
        db_memo.is_completed = memo.is_completed
        
    db_memo.updated_at = int(time.time() * 1000)
    db.commit()
    db.refresh(db_memo)
    return db_memo

def delete_memo(db: Session, memo_id: int):
    db_memo = db.query(models.Memo).filter(models.Memo.id == memo_id).first()
    if db_memo:
        db.delete(db_memo)
        db.commit()
        return True
    return False
