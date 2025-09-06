from fastapi import APIRouter
from sqlalchemy.orm import Session, sessionmaker
from ..database import engine, Base
from ..models import Order
from ..schemas import OrderCreate, OrderOut
from ..mq import publish_order_event

Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

router = APIRouter()

@router.post("/orders/", response_model=OrderOut)
async def create_order(order: OrderCreate):
    db: Session = SessionLocal()
    db_order = Order(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    await publish_order_event({"id": db_order.id, "user_id": db_order.user_id})
    return db_order
