from typing import List
from fastapi import FastAPI, Depends, HTTPException, status, responses,APIRouter
from sqlalchemy.orm import Session
from .. import models, schema, utilis
from ..database import get_db

router = APIRouter()

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.UserResponse)
def create_user(user: schema.UserCreate, db: Session = Depends(get_db)):
    user.password = utilis.hash_password(user.password)
   

    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}",status_code=status.HTTP_200_OK,response_model=schema.UserResponse)
def retrive_user(id:int,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return user.first()