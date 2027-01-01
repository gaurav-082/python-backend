from fastapi import FastAPI

from .routers import employee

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