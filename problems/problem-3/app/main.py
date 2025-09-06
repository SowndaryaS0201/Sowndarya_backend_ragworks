from fastapi import FastAPI
from app.routers import items_router

app = FastAPI()

# Register the items router
app.include_router(items_router.router)

