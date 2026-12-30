from app.repositories.order_repository import create_order, get_orders, get_order, update_status, cancel_order
def create_order_data(request): return create_order(request)
def get_all_orders(): return get_orders()
def get_order_detail(order_id): return get_order(order_id)
def get_customer_orders(customer_id): return get_orders(customer_id)
def update_order_status(order_id,status): return update_status(order_id,status)
def cancel_order_data(order_id): return cancel_order(order_id)
