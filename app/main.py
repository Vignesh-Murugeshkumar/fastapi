from fastapi import  FastAPI,params,responses,status,HTTPException,Depends
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import mode 
from . import models , schema ,utilis
from .database import engine,get_db
from .routes import post,users,auth,votes
app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(post.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(votes.router)

#================USER=================#
