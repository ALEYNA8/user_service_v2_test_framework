from fastapi import FastAPI, HTTPException
from order_service import OrderService
from repository import OrderRepository

app = FastAPI()

repo = OrderRepository()
service = OrderService(repo)


@app.post("/order")
def create_order(data: dict):
    try:
        return service.create_order(data["user_id"], data["amount"])
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
