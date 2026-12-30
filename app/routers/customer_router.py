from fastapi import APIRouter
from app.schemas.customer_schema import Customer
from app.controllers.customer_controller import customer
customer_router=APIRouter(prefix="/customers",tags=["Customer"])
@customer_router.post("/")
def create(request:Customer): return customer.create_customer(request)
@customer_router.get("/")
def get_all(): return customer.get_all_customers()
@customer_router.get("/{id}")
def get_one(id:int): return customer.get_customer(id)
@customer_router.put("/{id}")
def update(id:int,request:Customer): return customer.update_customer_data(id,request)
@customer_router.delete("/{id}")
def delete(id:int): return customer.delete_customer_data(id)
