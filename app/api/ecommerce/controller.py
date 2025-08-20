from fastapi import HTTPException # type: ignore
from api.ecommerce.service import *
from api.ecommerce.model import *
from fastapi.encoders import jsonable_encoder


# ----------------------------------- Product API -----------------------------------

def create_product_controller(db, request, dependencies):
    get_product = create_product_service(db, request, dependencies)
    if get_product:
        return {
            "message": "Product created successfully.",
            "product_details": get_product["product_details"],
            "variant_details": get_product["variant_details"],
            "success": True
        }
    else:
        raise ValueError("Something went wrong.")
    
def update_product_controller(product_id, db, request, user_id):
    get_product = update_product_service(product_id, db, request, user_id)

    serialized_data = {
        "product_details": jsonable_encoder(get_product["product_details"]),
    }

    if get_product:
        return {
            "message": "Product updated successfully.",
            "data": serialized_data, 
            "success": True
        }
    else:
        raise HTTPException(status_code=400, detail={"message" : "Product not found.", "success": False})
    
def get_all_product_controller(db, search, page, limit, dependencies):
    get_product = get_all_product_service(db, search, page, limit, dependencies)
    if get_product["data"] != []:
        return {
                "message": "Data fetched successfully.",
                "data": get_product["data"],
                "total_records": get_product["total_records"],
                "total_pages": get_product["total_pages"],
                "page": get_product["page"],
                "limit": get_product["limit"],
                "success": True
            }
    else:
        return {"message" : "No records found.", "success": True}
 
