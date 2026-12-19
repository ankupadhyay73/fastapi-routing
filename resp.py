from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,EmailStr

app = FastAPI(title = 'User req/resp structure')

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserResp(BaseModel):
    id:int
    username:str
    email: str

@app.post("/users", response_model=UserResp, status_code=201)
async def create_user(user:UserCreate):
    ank_user = {
        "id": 101,
        "username": user.name,
        "email": user.email,
        "password": user.password
    }

    return ank_user

