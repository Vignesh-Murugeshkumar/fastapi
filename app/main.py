from fastapi import  FastAPI,params,responses,status,HTTPException,Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import mode 
from . import models , schema ,utilis
from .database import engine,get_db
from .routes import post,users,auth,votes

app = FastAPI()


origins=["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(post.router)
app.include_router(users.router)    
app.include_router(auth.router)
app.include_router(votes.router)