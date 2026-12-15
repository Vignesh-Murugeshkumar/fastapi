from fastapi import  FastAPI,params,responses,status,HTTPException,Depends
from pydantic import BaseModel
from typing import Optional
import psycopg2
from psycopg2.extras import RealDictCursor as rDC
import time
from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import mode 
from . import models
from .database import engine,get_db
models.Base.metadata.create_all(bind=engine)

app = FastAPI()


class Post(BaseModel):
    title: str
    content: str
    published: bool = True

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

my_posts=[{"title": "First Post", "content": "This is the content of the first post","id":1, "published": True, "rating": 5},{"title": "Second Post", "content": "This is the content of the second post","id":2, "published": False, "rating": None}]
next_id=3

def locate_post(id):
    n=len(my_posts)
    low=0
    high=n-1
    mid=low + (high-low)//2
    while low<=high:
        mid=low + (high-low)//2
        if my_posts[mid]["id"]==id:
            return my_posts[mid]
        elif my_posts[mid]["id"]<id:
            low=mid+1
        else:
            high=mid-1
    return None
 
@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}
@app.get("/sqlalchemy")
def test_posts(db:Session=Depends(get_db)):
    posts=db.query(models.Post).all()
    return {"data":posts}
@app.get("/post")
def get_post(db:Session=Depends(get_db)):
    #cursor.execute("SELECT * FROM posts")
    #my_posts=cursor.fetchall()
    posts=db.query(models.Post).all()
    return {"data":posts}

@app.post("/post",status_code=status.HTTP_201_CREATED)
def create_post(Post: Post,db:Session=Depends(get_db)):
#    cursor.execute("INSERT INTO posts (title, content, published) VALUES (%s, %s, %s)returning * ", (post.title, post.content, post.published))
#    new_post=cursor.fetchone()
#    conn.commit()
    
    new_post = models.Post(**Post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return {"data": new_post}
@app.get("/post/latest")
def get_latest_post(db: Session = Depends(get_db)):
    latest_post = db.query(models.Post).order_by(models.Post.created_at.desc()).first()
    if not latest_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No posts found")
    return {"data": latest_post}
    

@app.get("/post/{id}")
def find_post(id:int, db:Session=Depends(get_db)):
    # cursor.execute("""select * from posts where id=%s""",(str(id),))
    # post=cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id==id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post does not exist")
    return {"post": post}

@app.delete("/post/{id}" ,status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session=Depends(get_db)):
    # cursor.execute("""delete from posts where id=%s returning *""",(str(id),))
    # deleted_post=cursor.fetchone()
    # conn.commit()
    deleted_post=db.query(models.Post).filter(models.Post.id==id)

    if not deleted_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post does not exist")
    deleted_post.delete(synchronize_session=False)
    db.commit()

    return responses.Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/post/{id}")
def update_post(id: int, updated_post: Post, db: Session = Depends(get_db)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post does not exist")
    post_query.update(
    {
        models.Post.title: updated_post.title,
        models.Post.content: updated_post.content,
        models.Post.published: updated_post.published,
    },
    synchronize_session=False,
)
    db.commit()
    db.refresh(post)
    return {"data": post_query.first()}
