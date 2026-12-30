from pydantic import BaseModel, Field
from typing import List
from enum import Enum

class OrderItem(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

class OrderPlacement(BaseModel):
    customer_id: int
    items: List[OrderItem] = Field(min_length=1)

class OrderStatus(str, Enum):
    Pending="Pending"
    Confirmed="Confirmed"
    Processing="Processing"
    Shipped="Shipped"
    Delivered="Delivered"
    Cancelled="Cancelled"

class StatusUpdate(BaseModel):
    status: OrderStatus
