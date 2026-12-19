from fastapi import FastAPI,Depends
from pydantic import BaseModel, Field
from typing import Annotated
app = FastAPI()

class Message(BaseModel):
    text:Annotated[str, Field(min_length = 50, description="min length must be 50")]

@app.post("/posts")
async def messages(message: Message = None):
    if Message is None:
        return HTTPException(status_code=422, label="message is required")

    return f"{message.text} processed. "


async def common_pagination(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


async def get_db():
    conn = open_database_connection()
    try:
        yield db
    finally:
        db.close()

@app.get("/items")
async def read_items(
    pagination: Annotated[dict, Depends(common_pagination)],
):
    return {"pagination": pagination, "status": "Authorized"}