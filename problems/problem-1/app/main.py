from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, tasks

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management API", version="0.1.0")

app.include_router(users.router)
app.include_router(tasks.router)

# ✅ Root endpoint (this fixes the 404)
@app.get("/")
def root():
    return {"message": "Task Manager API is running 🚀"}
