from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import db
from app import models

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.post("/")
def create_user(email: str, db: Session = Depends(db.get_session)):
    user = models.User( email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
