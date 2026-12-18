from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from .. import models, schema
from ..database import get_db
from . import oauth2

router = APIRouter(prefix="/votes", tags=["Votes"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(
    vote: schema.Vote,
    response: Response,
    db: Session = Depends(get_db),
    current_user: schema.TokenData = Depends(oauth2.get_current_user),
):
    user_id = current_user.id
    if db.get(models.Post, vote.post_id) is None:
        raise HTTPException(status_code=404, detail="Post does not exist")

    existing = (
        db.query(models.Vote)
        .filter(models.Vote.post_id == vote.post_id, models.Vote.user_id == user_id)
        .first()
    )

    if vote.dir == 1:
        if existing is not None:
            raise HTTPException(status_code=409, detail="You already voted on this post")
        db.add(models.Vote(post_id=vote.post_id, user_id=user_id))
        db.commit()
        return {"message": "successfully added vote"}

    if existing is None:
        raise HTTPException(status_code=404, detail="Vote does not exist")
    db.delete(existing)
    db.commit()
    response.status_code = status.HTTP_200_OK
    return {"message": "successfully deleted vote"}
