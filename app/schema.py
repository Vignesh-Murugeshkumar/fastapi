from pydantic import BaseModel, EmailStr
from datetime import datetime





class Postbase(BaseModel):
    title:str
    content:str
    published:bool=True

class PostCreate(Postbase):
    pass

class UserCreate(BaseModel):
    email:EmailStr
    password: str

class postResponse(Postbase):
    id:int
    created_at:datetime
    class Config:
        orm_mode=True

class UserResponse(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime

    class Config:
        orm_mode=True


class userLogin(BaseModel):
    email:EmailStr
    password:str