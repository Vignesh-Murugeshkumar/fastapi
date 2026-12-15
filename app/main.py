from fastapi import  FastAPI,params,responses,status,HTTPException
from pydantic import BaseModel
from typing import Optional
import psycopg2
from psycopg2.extras import RealDictCursor as rDC
import time

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating : Optional[int] = None

while True:
    try:
        conn = psycopg2.connect(host='localhost', database='instagram', user='postgres', password='Vicky@2104',cursor_factory=rDC)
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
@app.get("/post")
def get_post():
    cursor.execute("SELECT * FROM posts")
    my_posts=cursor.fetchall()
    return {"data":my_posts}

@app.post("/post",status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    post_dict = post.model_dump()
    print(post_dict)
    global next_id
    post_dict["id"] = next_id
    next_id += 1
    my_posts.append(post_dict)
    
    return {"data":post_dict}

@app.get("/post/latest")
def get_latest_post():
    post = my_posts[-1]
    return {"latest_post": post}

@app.get("/post/{id}")
def find_post(id:int):
    post = locate_post(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return {"post_detail": f"this is your post {id} and deatils are {post}"}

@app.delete("/post/{id}" ,status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int):
    post = locate_post(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    my_posts.remove(post)
    return responses.Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/post/{id}")
def update_post(id:int, updated_post: Post):
    post=locate_post(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    post.update(updated_post.model_dump())
    return {"data": post}