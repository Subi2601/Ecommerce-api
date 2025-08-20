from fastapi import HTTPException # type: ignore
from api.cart.service import *
from api.cart.model import *

# ----------------------------------- Cart API -----------------------------------

def add_to_cart_controller(cart_request, db, user_id):

    get_user = db.query(AuthUser).filter(AuthUser.id == user_id).first()
    if get_user is None:
        raise HTTPException(status_code=400, detail={"message" : "User not found.", "success": False})


    get_product = db.query(Product).filter(Product.id == cart_request.product_id).first()
    if get_product is None:
        raise HTTPException(status_code=400, detail={"message" : "Product not found.", "success": False})


    get_variant = db.query(ProductVariant).filter(ProductVariant.id == cart_request.variant_id).first()
    if get_variant is None or get_variant.total_stock < cart_request.quantity:
        raise HTTPException(status_code=400, detail={"message" : "Product out of stock.", "success": False})

    get_details = add_to_cart_service(db, cart_request, user_id)
    if get_details is None:
        return{"message": "No records found.", "success": True}
    return {
        "message": "Product added to cart successfully.",
        "data": get_details,
        "success": True
    }

def update_cart_quantity_controller(cart_request, db, cart_id, user_id):
    check_cart = db.query(UserCart).filter(UserCart.id == cart_id, UserCart.is_delete == False).first()
    if check_cart is None:
        raise HTTPException(status_code=400, detail={"message" : "Cart item not found.", "success": False})
    
    get_details = update_cart_quantity_service(db, cart_request, cart_id, user_id, check_cart)
    if get_details is None:
        return{"message": "No records found.", "success": True}
    return {
        "message": "Product quantity updated successfully.",
        "data": get_details,
        "success": True
    }

def remove_from_cart_controller(db, product_id, varinat_id, user_id):
    get_details = remove_from_cart_service(db, product_id, varinat_id, user_id)
    if get_details is None:
        return{"message": "No records found.", "success": True}
    return {
        "message": "Product removed from cart successfully.",
        "data": get_details,
        "success": True
    }

def clear_cart_controller(db, user_id):
    get_details = clear_cart_service(db, user_id)
    if get_details is None:
        return{"message": "No records found.", "success": True}
    return {
        "message": "Cart cleared successfully.",
        "success": True
    }