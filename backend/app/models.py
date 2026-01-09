from sqlalchemy import Column, Integer, String, Float, BigInteger, Boolean
from .database import Base

class Memo(Base):
    __tablename__ = "memos"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String)
    is_todo = Column(Boolean, default=False)
    is_completed = Column(Boolean, default=False)
    created_at = Column(BigInteger, index=True)
    updated_at = Column(BigInteger, index=True)

class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String, unique=True, index=True)
    date = Column(String) # YYYY-MM-DD
    timestamp = Column(BigInteger, index=True)
    type = Column(String, index=True) # WEIGHT, BP_AM, BP_PM, FINANCE
    
    value1 = Column(Float) # Weight / Systolic / Total Assets
    value2 = Column(Float, nullable=True) # Diastolic / Market Value
    
    diff = Column(Float, default=0.0)
    percent = Column(Float, default=0.0)
    
    note = Column(String, nullable=True)

