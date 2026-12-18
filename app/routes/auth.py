from fastapi import APIRouter, Depends, status, HTTPException,Response
from ..database import get_db
from fastapi.security import OAuth2PasswordRequestForm
from .. import schema, models, utilis
from sqlalchemy.orm import Session
from typing import List
from . import oauth2

router=APIRouter(prefix='/auth',tags=['Authentication'])

from fastapi.security import OAuth2PasswordRequestForm

@router.post("/login")
def login(
    user_cred: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(
        models.User.email == user_cred.username
    ).first()

    if not user or not utilis.verify_password(
        user_cred.password, user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

    access_token = oauth2.create_access_token(
        data={"user_id": user.id}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }