from fastapi import APIRouter
from app.schemas.product_schema import Product
from app.controllers.product_controller import product

product_router=APIRouter(prefix="/products",tags=["Product"])


@product_router.post("/")
def create(request:Product): return product.create_product(request)
@product_router.get("/")
def get_all(): return product.get_all_products()
@product_router.get("/{id}")
def get_one(id:int): return product.get_product(id)
@product_router.put("/{id}")
def update(id:int,request:Product): return product.update_product_data(id,request)
@product_router.delete("/{id}")
def delete(id:int): return product.delete_product_data(id)
