from fastapi import HTTPException
from app.services.customer_service import create_customer_data, get_all_customers, get_customer_detail, update_customer, delete_customer_detail
from app.response.response_model import SuccessResponseModel
class CustomerController:
    def create_customer(self,request):
        try: return SuccessResponseModel(create_customer_data(request),"Successfully created Customer")
        except Exception as e: raise HTTPException(400,str(e))
    def get_all_customers(self):
        try: return SuccessResponseModel(get_all_customers(),"Successfully retrieved customers")
        except Exception as e: raise HTTPException(400,str(e))
    def get_customer(self,id):
        try:
            data=get_customer_detail(id)
            if data is None: raise HTTPException(404,"Customer not found")
            return SuccessResponseModel(data,"Successfully retrieved Customer")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
    def update_customer_data(self,id,request):
        try:
            if not update_customer(id,request): raise HTTPException(404,"Customer not found")
            return SuccessResponseModel(True,"Successfully updated Customer")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
    def delete_customer_data(self,id):
        try:
            if not delete_customer_detail(id): raise HTTPException(404,"Customer not found")
            return SuccessResponseModel(True,"Successfully deleted Customer")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
customer = CustomerController()
