# db.py - DB engine and session helpers
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from dotenv import load_dotenv

load_dotenv()  # loads .env if present

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://dev:dev@localhost:5432/expenses")

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=engine))

def get_session():
    return SessionLocal()
