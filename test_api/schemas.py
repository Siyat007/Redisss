from pydantic import BaseModel,EmailStr

class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str

class Userlogin(BaseModel):
    username:str
    password:str

class userResponse(BaseModel):
    id:int
    username:str
    email:EmailStr
    