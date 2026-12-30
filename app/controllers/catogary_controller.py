from fastapi import HTTPException
from app.services.category_service import create_category_data, get_all_categorys, get_category_detail, update_category, delete_category_detail
from app.response.response_model import SuccessResponseModel

class CategoryController:

    def create_category(self,request):
        try: return SuccessResponseModel(create_category_data(request),"Successfully created Category")
        except Exception as e: raise HTTPException(400,str(e))

    def get_all_categorys(self):
        try: return SuccessResponseModel(get_all_categorys(),"Successfully retrieved categorys")
        except Exception as e: raise HTTPException(400,str(e))
    def get_category(self,id):
        try:
            data=get_category_detail(id)
            if data is None: raise HTTPException(404,"Category not found")
            return SuccessResponseModel(data,"Successfully retrieved Category")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
    def update_category_data(self,id,request):
        try:
            if not update_category(id,request): raise HTTPException(404,"Category not found")
            return SuccessResponseModel(True,"Successfully updated Category")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))
    def delete_category_data(self,id):
        try:
            if not delete_category_detail(id): raise HTTPException(404,"Category not found")
            return SuccessResponseModel(True,"Successfully deleted Category")
        except HTTPException: raise
        except Exception as e: raise HTTPException(400,str(e))


category = CategoryController()
