from fastapi import FastAPI

app = FastAPI(title="User Service")

@app.get("/orders")
def get_users():
    return [{"id": 1, "name": "John"}, {"id": 2, "name": "Alice"}]

