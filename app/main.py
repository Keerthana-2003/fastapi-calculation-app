# app/main.py
from fastapi import FastAPI
from .database import engine, Base
from .routers import users, calculations

# create tables (for dev/demo) - in production use alembic
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Calculation API")

app.include_router(users.router)
app.include_router(calculations.router)
