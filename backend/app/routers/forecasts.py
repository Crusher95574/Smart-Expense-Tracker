from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import db, crud
from worker.forecast_worker import generate_user_forecast
from ..schemas import ForecastOut
from typing import Optional

router = APIRouter()

def get_db():
    session = db.get_session()
    try:
        yield session
    finally:
        session.close()

@router.post("/generate/{user_id}")
def generate(user_id: int, db: Session = Depends(get_db)):
    # For demo we call worker synchronously. In prod use background queue.
    payload = generate_user_forecast(user_id)
    if "error" in payload:
        raise HTTPException(status_code=400, detail=payload["error"])
    # Save forecast to DB
    f = crud.save_forecast(db, user_id=user_id, model_name="prophet", horizon_days=payload.get("horizon_days", 30), payload=payload)
    return f

@router.get("/latest/{user_id}", response_model=ForecastOut)
def latest(user_id: int, db: Session = Depends(get_db)):
    f = crud.get_latest_forecast(db, user_id)
    if not f:
        raise HTTPException(status_code=404, detail="No forecast found")
    return f
