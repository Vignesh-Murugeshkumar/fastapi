from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, text, ForeignKey, func, select
from .database import Base
from sqlalchemy.orm import column_property, relationship



class Vote(Base):
    __tablename__="Votes"
    user_id = Column(Integer, ForeignKey("Users.id", ondelete="CASCADE"), primary_key=True)
    post_id = Column(Integer, ForeignKey("Posts.id", ondelete="CASCADE"), primary_key=True)


class Post(Base):
    __tablename__="Posts"
    id = Column(Integer,primary_key=True,nullable=False)
    title=Column(String,nullable=False)
    content=Column(String,nullable=False)
    published=Column(Boolean,server_default='TRUE',nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    owner_id = Column(Integer, ForeignKey("Users.id", ondelete="CASCADE"), nullable=False)

    owner = relationship("User")
    votes = column_property(
        select(func.count(Vote.post_id))
        .where(Vote.post_id == id)
        .correlate_except(Vote)
        .scalar_subquery()
    )


  
class User(Base):
    __tablename__="Users"
    id = Column(Integer,primary_key=True,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    phone_number = Column(String, nullable=True)