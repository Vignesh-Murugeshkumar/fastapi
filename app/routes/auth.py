from fastapi import APIRouter, Depends, status, HTTPException,Response
from ..database import get_db
from .. import schema, models, utilis
from sqlalchemy.orm import Session

router=APIRouter(tags=['Authentication'])

@router.post('/login')
def login(user_cred:schema.userLogin,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email==user_cred.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")

    hashed_password: str = user.password
    if not utilis.verify_password(user_cred.password, hashed_password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credentials")
    