
from fastapi import FastAPI, Path, Query
from pydantic import Field,model_validator, BaseModel,EmailStr
from typing import Annotated

app = FastAPI()
class OrderCreate(BaseModel):
    customer_email: EmailStr
    item_name: str = Field(min_length=2)
    regular_price:float = Field(gt=0)
    discount_price: float = Field(default = None, gt=0)

    @model_validator(mode='after')
    def check_discount(self):
        if self.discount_price and self.discount_price > self.regular_price:
            raise ValueError("Discount value must be greater than regular price")
        return self


@app.post("/users/{user_id}/orders")
async def create_order(user_id:Annotated[int, Path(ge = 1, description = 'must be +ve id')],order: OrderCreate,notify: Annotated[bool, Query()] = True):
    return {"user_id": user_id, "order": order, "notify": notify}