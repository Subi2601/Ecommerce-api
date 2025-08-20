from fastapi import HTTPException # type: ignore
from api.admin.service import *
from api.admin.model import AuthUser

def auth_login_controller(db, request):
    get_details = auth_login_service(db, request)
    if get_details is None:
        raise HTTPException(status_code=400, detail={"message" : "Invalid User.", "success": False})
    return {
        "message": "Logged in successfully.",
        "data": get_details,
        "success": True
    }

def create_admin_user_controller(db, request):
    get_email = db.query(AuthUser).filter(AuthUser.email == request.email.lower(), AuthUser.is_active == True).first()
    if get_email is not None:
        raise HTTPException(status_code=400, detail={"message" : "Email already exists.", "success": False})
    
    get_phone_number = db.query(AuthUser).filter(AuthUser.phone_number == request.phone_number, AuthUser.is_active == True).first()
    if get_phone_number is not None:
        raise HTTPException(status_code=400, detail={"message" : "Phone number already exists.", "success": False})
    
    new_user = create_admin_user_service(db, request)
    return {
        "message": "You have been registered successfully.",
        "data": new_user,
        "success": True
    }

def get_all_user_controller(db, search, page, limit):
    get_all_user = get_all_user_service(db, search, page, limit)
    if get_all_user["data"] == []:
        return {"message" : "No records found.", "success": True}
    return {
        "message": "Data fetched successfully.", 
        "data": get_all_user["data"],
        "total_records": get_all_user["total_records"],
        "total_pages": get_all_user["total_pages"],
        "page": get_all_user["page"],
        "limit": get_all_user["limit"], 
        "success": True
    }

