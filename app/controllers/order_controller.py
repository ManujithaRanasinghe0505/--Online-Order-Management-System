from fastapi import HTTPException
from app.services.order_service import create_order_data,get_all_orders,get_order_detail,get_customer_orders,update_order_status,cancel_order_data
from app.response.response_model import SuccessResponseModel
class OrderController:
    def create_order(self,request):
        try: return SuccessResponseModel(create_order_data(request),"Successfully created order")
        except Exception as e: raise HTTPException(400,str(e))
    def get_all_orders(self):
        try: return SuccessResponseModel(get_all_orders(),"Successfully retrieved orders")
        except Exception as e: raise HTTPException(400,str(e))
    def get_order(self,id):
        data=get_order_detail(id)
        if data is None: raise HTTPException(404,"Order not found")
        return SuccessResponseModel(data,"Successfully retrieved order")
    def get_customer_orders(self,id):
        return SuccessResponseModel(get_customer_orders(id),"Successfully retrieved customer orders")
    def update_status(self,id,request):
        if not update_order_status(id,request.status.value): raise HTTPException(404,"Order not found or cancelled")
        return SuccessResponseModel(True,"Successfully updated order status")
    def cancel_order(self,id):
        try:
            if not cancel_order_data(id): raise HTTPException(404,"Order not found")
            return SuccessResponseModel(True,"Order cancelled and stock restored")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
order_obj=OrderController()
