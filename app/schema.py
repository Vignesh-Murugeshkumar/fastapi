from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Annotated

class UserResponse(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime

    class Config:
        from_attributes = True


class userLogin(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str
class TokenData(BaseModel):
    id: int




class Postbase(BaseModel):
    title:str
    content:str
    published:bool=True

class PostCreate(Postbase):
    pass

class UserCreate(BaseModel):
    email:EmailStr
    password: str
    owner_id:int

class postResponse(Postbase):
    id:int
    created_at:datetime
    owner_id:int
    owner:UserResponse
    votes:int 
    class Config:
        from_attributes = True

class Vote(BaseModel):
    post_id:int
    dir:Annotated[int, Field(ge=0, le=1)]
    class Config:
        from_attributes= True