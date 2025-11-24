from sqlalchemy.orm import Session
from . import models
from datetime import date

def create_expense(db: Session, user_id: int, date_: date, amount: float, currency: str = "USD", merchant: str = None, note: str = None, category: str = None):
    exp = models.Expense(user_id=user_id, date=date_, amount=amount, currency=currency, merchant=merchant, note=note, category=category)
    db.add(exp)
    db.commit()
    db.refresh(exp)
    return exp

def list_expenses(db: Session, user_id: int):
    return db.query(models.Expense).filter(models.Expense.user_id == user_id).order_by(models.Expense.date.desc()).all()

def save_forecast(db: Session, user_id: int, model_name: str, horizon_days: int, payload: dict):
    f = models.Forecast(user_id=user_id, model=model_name, horizon_days=horizon_days, payload=payload)
    db.add(f)
    db.commit()
    db.refresh(f)
    return f

def get_latest_forecast(db: Session, user_id: int):
    return db.query(models.Forecast).filter(models.Forecast.user_id==user_id).order_by(models.Forecast.generated_at.desc()).first()
