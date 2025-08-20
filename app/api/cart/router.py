from fastapi import APIRouter, Depends # type: ignore
from api.cart.model import *
from api.cart.controller import *
from api.cart.service import *
from api.cart.schema import *
from configuration.db import *
from sqlalchemy.orm import Session # type: ignore
from configuration.auth import *


user_cart_router = APIRouter()

# ----------------------------------- Cart API -----------------------------------

@user_cart_router.post("/api/v1/add_to_cart", tags=["Cart API."])
async def add_to_cart_router(
    cart_request: CartRequest, 
    db: Session = Depends(get_db), 
    dependencies: AuthUser = Depends(validate_token)
    ):
    return add_to_cart_controller(cart_request, db, dependencies["user_id"])

@user_cart_router.put("/api/v1/update_cart_quantity/{cart_id}", tags=["Cart API."])
async def update_cart_quantity_router(
    cart_id: str,
    cart_request: CartQuantityRequest, 
    db: Session = Depends(get_db), 
    dependencies: AuthUser = Depends(validate_token)
    ):
    return update_cart_quantity_controller(cart_request, db, cart_id,  dependencies["user_id"])


@user_cart_router.get("/api/v1/get_user_cart", tags=["Cart API."])
async def get_user_cart_router(
    db: Session = Depends(get_db), 
    dependencies: AuthUser = Depends(validate_token)
    ):
    return get_user_cart_service(db, dependencies["user_id"])

@user_cart_router.delete("/api/v1/remove_from_cart/{product_id}", tags=["Cart API."])
async def remove_from_cart_router(
    product_id: str,
    variant_id: str,
    db: Session = Depends(get_db), 
    dependencies: AuthUser = Depends(validate_token)
    ):
    return remove_from_cart_controller(db, product_id, variant_id, dependencies["user_id"])

@user_cart_router.delete("/api/v1/clear_cart", tags=["Cart API."])
async def clear_cart_router(
    db: Session = Depends(get_db), 
    dependencies: AuthUser = Depends(validate_token)
    ):
    return clear_cart_controller(db, dependencies["user_id"])