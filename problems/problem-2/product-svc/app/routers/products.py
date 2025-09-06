from fastapi import APIRouter
from sqlalchemy.orm import Session, sessionmaker
from ..database import engine, Base
from ..models import Product
from ..schemas import ProductCreate, ProductOut
from ..mq import publish_product_event

Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

router = APIRouter()

@router.post("/products/", response_model=ProductOut)
async def create_product(product: ProductCreate):
    db: Session = SessionLocal()
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    await publish_product_event({"id": db_product.id, "name": db_product.name})
    return db_product
