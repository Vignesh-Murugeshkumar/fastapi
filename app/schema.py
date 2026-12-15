from pydantic import BaseModel

class Postbase(BaseModel):
    title:str
    content:str
    published:bool=True

class PostCreate(Postbase):
    pass

