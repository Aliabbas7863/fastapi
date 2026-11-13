from datetime import datetime
from typing import Optional
from pydantic import BaseModel,EmailStr
class Post(BaseModel):
    title: str 
    content: str
    published: bool = True

class postbase(BaseModel):
    title: str 
    content: str
    published: bool = True

class postcreate(postbase):
    
    pass
# response modle for user
class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode=True
class post(postbase):
    title: str 
    owner_id: int
    created_at: datetime
    owner:UserOut
    
    class Config:
        orm_mode=True

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    class Config:
        orm_mode=True  


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None