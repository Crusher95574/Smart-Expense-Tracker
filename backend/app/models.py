from sqlalchemy import Column, Integer, Text, Numeric, Date, ForeignKey, TIMESTAMP, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(Text, unique=True, nullable=False)
    password_hash = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(Date, nullable=False)
    amount = Column(Numeric(12,2))
    currency = Column(Text, default='USD')
    category = Column(Text)
    merchant = Column(Text)
    note = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Forecast(Base):
    __tablename__ = "forecasts"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    model = Column(Text)
    horizon_days = Column(Integer)
    generated_at = Column(TIMESTAMP, server_default=func.now())
    payload = Column(JSON)
