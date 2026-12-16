from typing import List
from fastapi import FastAPI, Depends, HTTPException, status, responses,APIRouter
from sqlalchemy.orm import Session
from .. import models, schema
from ..database import engine, get_db

router = APIRouter(
    prefix="/post",
    tags=["Posts"]
)

@router.get("/")
def get_post(db:Session=Depends(get_db)):
    #cursor.execute("SELECT * FROM posts")
    #my_posts=cursor.fetchall()
    posts=db.query(models.Post).all()
    return posts

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.postResponse)
def create_post(Post: schema.PostCreate,db:Session=Depends(get_db)):
#    cursor.execute("INSERT INTO posts (title, content, published) VALUES (%s, %s, %s)returning * ", (post.title, post.content, post.published))
#    new_post=cursor.fetchone()
#    conn.commit()
    
    new_post = models.Post(**Post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/latest",status_code=status.HTTP_200_OK,response_model=schema.postResponse)
def get_latest_post(db: Session = Depends(get_db)):
    latest_post = db.query(models.Post).order_by(models.Post.created_at.desc()).first()
    if not latest_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No posts found")
    return latest_post
    

@router.get("/{id}")
def find_post(id:int, db:Session=Depends(get_db)):
    # cursor.execute("""select * from posts where id=%s""",(str(id),))
    # post=cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id==id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post does not exist")
    return post

@router.delete("/{id}" ,status_code=status.HTTP_204_NO_CONTENT)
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



@router.put("/{id}",status_code=status.HTTP_200_OK,response_model=schema.postResponse)
def update_post(id: int, updated_post: schema.PostCreate, db: Session = Depends(get_db)):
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
    return post_query.first()