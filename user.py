
from app import  models,schemas,utils
from fastapi import FastAPI, HTTPException, Response, status,Depends,APIRouter
from  sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/",response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hash_password=utils.hash(user.password)
    user.password=hash_password
    user_email = db.query(models.User).filter(models.User.email == user.email).first()
    if user_email:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Email already registered")
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}",response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db),response_model=schemas.UserOut):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id: {id} was not found")
    return user