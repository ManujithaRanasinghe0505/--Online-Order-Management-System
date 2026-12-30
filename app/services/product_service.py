from app.repositories.product_repository import create_product as create_data, get_products as get_all_data, get_product as get_detail, update_product as update_data, delete_product as delete_data
def create_product_data(request): return create_data(request)
def get_all_products(): return get_all_data()
def get_product_detail(id): return get_detail(id)
def update_product(id,request): return update_data(id,request)
def delete_product_detail(id): return delete_data(id)
