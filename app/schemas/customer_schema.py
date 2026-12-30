from pydantic import BaseModel, EmailStr

class Customer(BaseModel):
    full_name: str
    email: EmailStr
    contact_number: str
    delivery_address: str
