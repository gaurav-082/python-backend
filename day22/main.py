from fastapi import FastAPI
from . import models
from .database import Base, engine
from .routers import employee

Base.metadata.create_all(bind = engine)

app = FastAPI(
    title = "Employee Management API",
    description= "A beginner-friendly REST API for employee management",
    version="1.0.0"
)

app.include_router(employee.router)

@app.get("/")
def home():
    return {
    "message": "Welcome to Employee Management API"
            }