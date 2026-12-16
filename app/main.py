from fastapi import  FastAPI,params,responses,status,HTTPException,Depends
from typing import Optional
import psycopg2
from psycopg2.extras import RealDictCursor as rDC
import time
from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import mode 
from . import models , schema ,utilis
from .database import engine,get_db
from .routes import post,users,auth

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

while True:
    try:
        conn = psycopg2.connect(host='localhost', database='shop_db', user='postgres', password='Vicky@2104',cursor_factory=rDC)
        cursor=conn.cursor()
        print("Database connection was successful")
        break
    except Exception as e:
        print("Database connection failed")
        print("Error details:", e)
        print(f"Error connecting to PostgreSQL: {e}")
        time.sleep(5)  



app.include_router(post.router)
app.include_router(users.router)
app.include_router(auth.router)


#================USER=================#
