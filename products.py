
from fastapi import FastAPI
from pydantic import BaseModel, field_validator, Field

app = FastAPI()

class Product(BaseModel):
    name:str = Field(min_length=1, max_length=100)
    price:float = Field(gt = 0)
    tags: list[str]

    @field_validator("name")
    @classmethod
    def name_must_not_be_text(cls, value: str):
        if "test" in value.lower():
            return ValueError("Product can't named 'test'")
        return value.title()
    


@app.get('/products')
async def products() -> Product:
    item = Product(name="Tim Cloman's tasty pumpkin seeds", price="79.00", tags = ['dryfruits'])
    return item



