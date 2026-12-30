from fastapi import APIRouter
from app.schemas.order_schema import OrderPlacement,StatusUpdate
from app.controllers.order_controller import order_obj
order_router=APIRouter(prefix="/orders",tags=["Orders"])
@order_router.post("/")
def create_order(request:OrderPlacement): return order_obj.create_order(request)
@order_router.get("/")
def get_orders(): return order_obj.get_all_orders()
@order_router.get("/customer/{customer_id}")
def get_customer_orders(customer_id:int): return order_obj.get_customer_orders(customer_id)
@order_router.get("/{id}")
def get_order(id:int): return order_obj.get_order(id)
@order_router.patch("/{id}/status")
def update_status(id:int,request:StatusUpdate): return order_obj.update_status(id,request)
@order_router.patch("/{id}/cancel")
def cancel_order(id:int): return order_obj.cancel_order(id)
