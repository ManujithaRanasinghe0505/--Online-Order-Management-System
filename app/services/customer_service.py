from app.repositories.customer_repository import create_customer as create_data, get_customers as get_all_data, get_customer as get_detail, update_customer as update_data, delete_customer as delete_data
def create_customer_data(request): return create_data(request)
def get_all_customers(): return get_all_data()
def get_customer_detail(id): return get_detail(id)
def update_customer(id,request): return update_data(id,request)
def delete_customer_detail(id): return delete_data(id)
