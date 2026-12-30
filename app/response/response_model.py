from fastapi import status, HTTPException
def SuccessResponseModel(data, message):
    return {"status": True, "data": data, "code": status.HTTP_200_OK, "message": message}
def ErrorResponseModel(error, code):
    raise HTTPException(status_code=code, detail=error)
