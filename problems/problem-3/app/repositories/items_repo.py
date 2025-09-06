from sqlalchemy.orm import Session
from app.models.items import Item

def get_item(db: Session, item_id: int):
    return db.query(Item).filter(Item.id == item_id).first()
