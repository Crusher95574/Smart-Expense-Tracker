from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import date
from datetime import datetime


class ExpenseCreate(BaseModel):
    user_id: int
    date: date
    amount: float
    currency: Optional[str] = "INR"
    category: Optional[str] = None
    merchant: Optional[str] = None
    note: Optional[str] = None

class ExpenseOut(BaseModel):
    id: int
    user_id: int
    date: date
    amount: float
    currency: Optional[str]
    category: Optional[str]
    merchant: Optional[str]
    note: Optional[str]

    class Config:
        orm_mode = True

class ForecastOut(BaseModel):
    id: int
    user_id: int
    model: str
    horizon_days: int
    generated_at: datetime
    payload: Any

    class Config:
        orm_mode = True

