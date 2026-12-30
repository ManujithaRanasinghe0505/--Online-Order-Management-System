from fastapi import APIRouter
from app.schemas.category_schema import Category
from app.controllers.catogary_controller import category

category_router=APIRouter(prefix="/categorys",tags=["Category"])


@category_router.post("/")
def create(request:Category):
    return category.create_category(request)

@category_router.get("/")
def get_all():
    return category.get_all_categorys()

@category_router.get("/{id}")
def get_one(id:int):
    return category.get_category(id)

@category_router.put("/{id}")
def update(id:int,request:Category):
    return category.update_category_data(id,request)

@category_router.delete("/{id}")
def delete(id:int):
    return category.delete_category_data(id)
