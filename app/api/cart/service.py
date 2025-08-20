from datetime import datetime
import json
from fastapi import HTTPException # type: ignore
from api.cart.model import *
from api.admin.model import *
from api.ecommerce.model import *

from configuration.db import *


# ------------------------------------ Cart APIs ------------------------------------

def add_to_cart_service(db, cart_request, user_id):
    existing_cart_item = (
        db.query(UserCart)
        .filter(
            UserCart.user_id == user_id,
            UserCart.product_id == cart_request.product_id,
            UserCart.variant_id == cart_request.variant_id,
            UserCart.is_active == True,
            UserCart.is_delete == False
        )
        .first()
    )

    if existing_cart_item:
        existing_cart_item.quantity += cart_request.quantity
        existing_cart_item.product_price=cart_request.product_price,
        existing_cart_item.total_price=cart_request.total_price
        existing_cart_item.updated_at = datetime.now(),
        existing_cart_item.updated_by = user_id
        db.commit()
        db.refresh(existing_cart_item)
        return existing_cart_item

    new_cart_item = UserCart(
        user_id=user_id,
        product_id=cart_request.product_id,
        variant_id=cart_request.variant_id,
        quantity=cart_request.quantity,
        product_price=cart_request.product_price,
        total_price=cart_request.total_price,
        is_active=True,
        is_delete=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        created_by=user_id,
        updated_by=user_id
    )
    db.add(new_cart_item)
    db.commit()
    db.refresh(new_cart_item)
    
    return new_cart_item

def update_cart_quantity_service(db, cart_request, cart_id, user_id, cart_item):
    cart_item.quantity = cart_request.quantity
    cart_item.selling_price = cart_request.selling_price    
    cart_item.updated_at = datetime.now()
    cart_item.updated_by = user_id
    db.commit()
    db.refresh(cart_item)
    return cart_item

def get_user_cart_service(db, user_id):
    user_cart_items = (
        db.query(UserCart, Product, ProductVariant)
        .outerjoin(Product, Product.id == UserCart.product_id)
        .outerjoin(ProductVariant, ProductVariant.id == UserCart.variant_id)
        .filter(
            UserCart.user_id == user_id,
            UserCart.is_active == True,
            UserCart.is_delete == False
        )
        .order_by(UserCart.updated_at.desc())  
        .all()
    )

    get_user = db.query(AuthUser).filter(AuthUser.id == user_id, AuthUser.is_active == True, AuthUser.is_delete == False).first()
    if not get_user:
        raise HTTPException(status_code=400, detail={"message":"User not found.", "success": False})
    total_items = len(user_cart_items)
    net_amount = sum(
        cart_item.product_price * cart_item.quantity * (1 - variant_item.discount / 100)
        for cart_item, _, variant_item in user_cart_items
    )
    
    total_mrp_price = sum(cart_item.total_price for cart_item, _, _ in user_cart_items)

    data = [
        {
            "id": cart_item.id,
            "product": {
                "product_id": product_item.id if product_item else None,
                "product_name": product_item.product_name if product_item else None,
                "quantity": cart_item.quantity,
                "product_price": cart_item.product_price,
                "total_price": cart_item.total_price,
                
                "variaant_id": variant_item.id if variant_item else None,
                "variant_name": variant_item.variant_name if variant_item else None,

            }
        }
        for cart_item, product_item, variant_item in user_cart_items
    ]

    if len(data) == 0:
        return {"message" : "Your cart is empty.", "success": True}
    
    response = {
        "message": "User cart fetched successfully.",
        "success": True,
        "data": data,
        "total_items": total_items,
        "order_summary": {
            "net_amount": net_amount,
            "total_mrp_price": total_mrp_price,
            "user_saved_amount": total_mrp_price - net_amount,
        }
    }

    
    return response

def remove_from_cart_service(db, product_id, variant_id, user_id):
    cart_item = (
        db.query(UserCart)
        .filter(
            UserCart.user_id == user_id,
            UserCart.product_id == product_id,
            UserCart.variant_id == variant_id,
            UserCart.is_active == True,
            UserCart.is_delete == False
        )
        .first()
    )


    if cart_item:
        cart_item.is_delete = True
        cart_item.updated_at = datetime.now()
        db.commit()
        db.refresh(cart_item)
        return cart_item

    return None

def clear_cart_service(db, user_id):
    user_cart_items = (
        db.query(UserCart)
        .filter(
            UserCart.user_id == user_id,
            UserCart.is_active == True,
            UserCart.is_delete == False
        )
        .all()
    )

    if user_cart_items:
        #
        for cart_item in user_cart_items:
            cart_item.is_delete = True
            cart_item.updated_at = datetime.now()
        db.commit()
        return user_cart_items

    return None