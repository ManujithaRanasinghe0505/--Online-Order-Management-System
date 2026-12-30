from app.repositories.category_repository import create_category as create_data, get_categories as get_all_data, get_category as get_detail, update_category as update_data, delete_category as delete_data

def create_category_data(request):
    return create_data(request)
def get_all_categorys():
    return get_all_data()
def get_category_detail(id):
    return get_detail(id)
def update_category(id,request):
    return update_data(id,request)
def delete_category_detail(id):
    return delete_data(id)
