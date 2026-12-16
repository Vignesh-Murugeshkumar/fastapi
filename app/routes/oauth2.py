from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone
from .. import schema
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from ..database import get_db
from sqlalchemy.orm import Session



oauth2_scheme=OAuth2PasswordBearer(tokenUrl="auth/login")

SECRET_KEY="5939f126fd5316436dddc4f6848e8237f2a4ad0fd099e78fdd6f8a9c656aa842"
ALGORITHM="HS256"
EXPIRATION_MINUTES=30

def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=EXPIRATION_MINUTES)
    to_encode.update({"exp":expire})

    encoded_jwt= jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return encoded_jwt

def verify_access_token(token:str,credentials_exception):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id=payload.get("user_id")
        if id is None:
            raise credentials_exception
        token_data=schema.TokenData(id=id)
    except JWTError:
        raise credentials_exception
    return token_data

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Could not validate credentials",headers={"WWW-Authenticate":"Bearer"})

    return verify_access_token(token,credentials_exception) 