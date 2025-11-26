from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
import io, pandas as pd
from .. import db, crud
from ..schemas import ExpenseCreate, ExpenseOut
from typing import List

router = APIRouter()

def get_db():
    session = db.get_session()
    try:
        yield session
    finally:
        session.close()

@router.post("/", response_model=ExpenseOut)
def add_expense(payload: ExpenseCreate, db: Session = Depends(get_db)):
    exp = crud.create_expense(db, user_id=payload.user_id, date_=payload.date, amount=payload.amount,
                              currency=payload.currency, category=payload.category, merchant=payload.merchant, note=payload.note)
    return exp

@router.post("/import-csv")
async def import_csv(file: UploadFile = File(...), user_id: int = 1, db: Session = Depends(get_db)):
    """
    Expects CSV columns: date, amount, merchant (optional), note (optional)
    """
    contents = await file.read()
    try:
        df = pd.read_csv(io.BytesIO(contents))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"CSV parse error: {e}")

    expected = {'date','amount'}
    if not expected.issubset(set(df.columns)):
        raise HTTPException(status_code=400, detail=f"CSV must contain columns: {expected}")

    inserted = 0
    for _, row in df.iterrows():
        try:
            crud.create_expense(db, user_id=user_id, date_=row['date'], amount=float(row['amount']),
                                merchant=row.get('merchant'), note=row.get('note'))
            inserted += 1
        except Exception:
            continue
    return {"imported": inserted}

@router.get("/list", response_model=List[ExpenseOut])
def list_user_expenses(user_id: int = 1, db: Session = Depends(get_db)):
    return crud.list_expenses(db, user_id)
