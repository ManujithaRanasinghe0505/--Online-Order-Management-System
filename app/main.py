from dotenv import load_dotenv
load_dotenv(override=True)
from fastapi import FastAPI
from app.database.connection import Base, engine

from app.models.category import Category
from app.models.customer import Customer
from app.models.product import Product
from app.models.order import Order, OrderItem

from app.routers.product_router import product_router
from app.routers.customer_router import customer_router
from app.routers.order_router import order_router
from app.routers.category_router import category_router

import uvicorn

app = FastAPI(
    title= "Online Order Management system",
    contact={
        "name": "Manujitha",
        "email": "manujitharanasinghe2802@gmail.com"
    }
)

@app.on_event("startup")
def startup():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

app.include_router(product_router)
app.include_router(customer_router)
app.include_router(order_router)
app.include_router(category_router)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)