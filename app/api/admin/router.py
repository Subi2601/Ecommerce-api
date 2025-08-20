from fastapi import APIRouter, Depends   # type: ignore
from api.admin.model import *
from api.admin.controller import *
from api.admin.service import *
from api.admin.schema import *
from configuration.db import *
from sqlalchemy.orm import Session # type: ignore
from configuration.auth import *

admin_router = APIRouter()

@admin_router.post("/api/v1/login", tags=["Auth API."])
async def auth_login(db: Session = Depends(get_db), request : AuthLoginSchema = None):
    return auth_login_controller(db, request)

@admin_router.post("/api/v1/signup", tags=["Auth API."])
async def create_admin_user(db: Session = Depends(get_db), request : AuthUserCreate = None):
    return create_admin_user_controller(db, request)


@admin_router.get("/api/v1/get_all_user", tags=["User Management API."])
async def get_all_user(
    db: Session = Depends(get_db), 
    search : str = None,
    page : int = 1,
    limit : int = 10,
    dependencies=Depends(validate_admin_token)
    ):
    return get_all_user_controller(db, search, page, limit)

@admin_router.get("/api/v1/get_user_by_id", tags=["User Management API."])
async def get_user_by_id(db: Session = Depends(get_db), dependencies=Depends(validate_token)):
    return get_user_by_id_service(db, dependencies["user_id"])
