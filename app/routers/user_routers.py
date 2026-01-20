from fastapi import APIRouter, Depends 
from sqlalchemy.orm import Session
from app.schemas.user_schemas import UserCreate, UserResponse 
from app.services.user_services import create_user
from app.config.database import SessionLocal

router = APIRouter(prefix="/users", tags=["Users"])
def get_db(): 
    db = SessionLocal() 
    try: 
        yield db 
    finally: 
        db.close()
@router.post("/", response_model= UserResponse) 
def add_user(user: UserCreate, db: Session = Depends(get_db)): 
    return create_user(db, user)