from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from .routers import expenses, forecasts
from . import models, db
from app.routers import users
import os

# On startup create tables if they don't exist (simple, dev-only)
models.Base.metadata.create_all(bind=db.engine)

app = FastAPI(title="Smart Expense Tracker API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React/Vite frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(users.router)
app.include_router(expenses.router, prefix="/api/expenses", tags=["expenses"])
app.include_router(forecasts.router, prefix="/api/forecasts", tags=["forecasts"])
