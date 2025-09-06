from fastapi import APIRouter
from sqlalchemy.orm import Session, sessionmaker
from ..database import engine, Base
from ..models import User
from ..schemas import UserCreate, UserOut
from ..mq import publish_user_event

Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

router = APIRouter()

@router.post("/users/", response_model=UserOut)
async def create_user(user: UserCreate):
    db: Session = SessionLocal()
    db_user = User(username=user.username, email=user.email, password=user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    # Publish event
    await publish_user_event({"id": db_user.id, "username": db_user.username})
    return db_user
