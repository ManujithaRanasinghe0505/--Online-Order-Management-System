from fastapi import HTTPException
from app.services.product_service import create_product_data, get_all_products, get_product_detail, update_product, delete_product_detail
from app.response.response_model import SuccessResponseModel
class ProductController:
    def create_product(self,request):
        try: return SuccessResponseModel(create_product_data(request),"Successfully created Product")
        except Exception as e: raise HTTPException(400,str(e))
    def get_all_products(self):
        try: return SuccessResponseModel(get_all_products(),"Successfully retrieved products")
        except Exception as e: raise HTTPException(400,str(e))
    def get_product(self,id):
        try:
            data=get_product_detail(id)
            if data is None: raise HTTPException(404,"Product not found")
            return SuccessResponseModel(data,"Successfully retrieved Product")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
    def update_product_data(self,id,request):
        try:
            if not update_product(id,request): raise HTTPException(404,"Product not found")
            return SuccessResponseModel(True,"Successfully updated Product")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
    def delete_product_data(self,id):
        try:
            if not delete_product_detail(id): raise HTTPException(404,"Product not found")
            return SuccessResponseModel(True,"Successfully deleted Product")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
product = ProductController()
