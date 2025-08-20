from fastapi import APIRouter, Depends, File, UploadFile, Form # type: ignore
from api.ecommerce.model import *
from api.ecommerce.controller import *
from api.ecommerce.service import *
from api.ecommerce.schema import *
from configuration.db import *
from sqlalchemy.orm import Session # type: ignore
from configuration.auth import *
from typing import Optional


# ----------------------------------- Product API -----------------------------------

product_router = APIRouter()

@product_router.post("/api/v1/create_product", tags=["Product API."])
async def create_product_router(
    db: Session = Depends(get_db),
    dependencies=Depends(validate_admin_token),
    request: ProductSchema = None

):
    
    return create_product_controller(db, request, dependencies)
    
@product_router.put("/api/v1/update_product/{product_id}", tags=["Product API."])
async def update_product_router(
    product_id: str,
    db: Session = Depends(get_db),
    dependencies=Depends(validate_admin_token),
    request: ProductUpdateSchema = None
):

    return update_product_controller(product_id, db, request, dependencies["user_id"])

@product_router.get("/api/v1/get_all_product", tags=["Product API."])
async def get_all_product_router(
    db: Session = Depends(get_db), 
    search : str = None,
    page : int = 1,
    limit : int = 10,
    dependencies=Depends(validate_token)
    ):
    return get_all_product_controller(db, search, page, limit, dependencies)
