from pydantic import BaseModel, Field
from decimal import Decimal


class Product(BaseModel):
    product_name: str
    description: str = ""
    price: Decimal = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    category_id: int
