from fastapi import FastAPI, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from typing import List, Optional, Dict
from pydantic import BaseModel
from openai import OpenAI
import os

from . import models, schemas, crud
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/api/records", response_model=schemas.Record)
def create_record(record: schemas.RecordCreate, db: Session = Depends(get_db)):
    return crud.create_record(db=db, record=record)

@app.get("/api/records/latest", response_model=Optional[schemas.Record])
def read_latest_record(type: str, db: Session = Depends(get_db)):
    return crud.get_latest_record(db, type=type)

@app.get("/api/records/history", response_model=List[schemas.Record])
def read_records(type: str, limit: int = 7, db: Session = Depends(get_db)):
    return crud.get_records(db, type=type, limit=limit)

# Memo Endpoints
@app.get("/api/memos", response_model=List[schemas.Memo])
def read_memos(type: str = "all", status: str = "all", db: Session = Depends(get_db)):
    # type: all, todo, note
    # status: all, pending, completed
    type_filter = type if type != "all" else None
    status_filter = status if status != "all" else None
    return crud.get_memos(db, type=type_filter, status=status_filter)

@app.post("/api/memos", response_model=schemas.Memo)
def create_memo(memo: schemas.MemoCreate, db: Session = Depends(get_db)):
    return crud.create_memo(db=db, memo=memo)

@app.patch("/api/memos/{memo_id}", response_model=schemas.Memo)
def update_memo(memo_id: int, memo: schemas.MemoUpdate, db: Session = Depends(get_db)):
    db_memo = crud.update_memo(db, memo_id=memo_id, memo=memo)
    if not db_memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return db_memo

@app.delete("/api/memos/{memo_id}")
def delete_memo(memo_id: int, db: Session = Depends(get_db)):
    success = crud.delete_memo(db, memo_id=memo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Memo not found")
    return {"ok": True}

# AI Generation
class SummaryRequest(BaseModel):
    finance: Optional[dict] = None
    weight: Optional[dict] = None
    bp_am: Optional[dict] = None
    bp_pm: Optional[dict] = None

@app.post("/api/generate-summary")
def generate_summary(data: SummaryRequest):
    client = OpenAI(api_key="sk-55973f042dff473cb2e1c1b8f0a12ef0", base_url="https://api.deepseek.com")
    
    prompt = f"""
    Analyze the following daily data deeply and generate 3 distinctive daily summaries (20-35 Chinese characters).
    Logic:
    - If Wealth goes UP: Celebrate or tease about spending.
    - If Wealth goes DOWN: Comfort or joke about "eating soil".
    - If Weight goes UP: Self-deprecating humor about food.
    - If Weight goes DOWN: Praise discipline.
    - BP normal? Mention peace of mind. BP high? Joke about stress.

    Styles:
    1. Poetic & Emotional (Deep connection to the data changes)
    2. Funny/Internet Slang (Roast the data directly)
    3. Investment/Analyst Tone (Treat life as a stock market)

    Return ONLY the 3 sentences separated by newlines. No numbering.

    Data:
    Wealth: {data.finance.get('value1') if data.finance else 'N/A'} (Change: {data.finance.get('diff') if data.finance else '0'})
    Weight: {data.weight.get('value1') if data.weight else 'N/A'} (Change: {data.weight.get('diff') if data.weight else '0'})
    BP AM: {data.bp_am.get('value1')}/{data.bp_am.get('value2') if data.bp_am else 'N/A'}
    BP PM: {data.bp_pm.get('value1')}/{data.bp_pm.get('value2') if data.bp_pm else 'N/A'}
    """

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "You are a witty and mindful life assistant. You speak in Chinese."},
                {"role": "user", "content": prompt},
            ],
            stream=False
        )
        content = response.choices[0].message.content
        options = [line.strip() for line in content.split('\n') if line.strip()]
        return {"options": options[:3]}
    except Exception as e:
        print(f"AI Error: {e}")
        return {"options": ["保持热爱，奔赴山海", "今天也是闪闪发光的一天", "生活明朗，万物可爱"]}
