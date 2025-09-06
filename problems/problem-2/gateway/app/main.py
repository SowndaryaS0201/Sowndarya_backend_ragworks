from fastapi import FastAPI
import httpx

app = FastAPI(title="API Gateway")

# Base URLs inside Docker (service name + container port)
USER_SERVICE = "http://user-svc:8000"
PRODUCT_SERVICE = "http://product-svc:8000"
ORDER_SERVICE = "http://order-svc:8000"


@app.get("/users")
async def get_users():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{USER_SERVICE}/users")  # Your user-svc endpoint
        return response.json()


@app.get("/products")
async def get_products():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{PRODUCT_SERVICE}/products")  # Your product-svc endpoint
        return response.json()


@app.get("/orders")
async def get_orders():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{ORDER_SERVICE}/orders")  # Your order-svc endpoint
        return response.json()
