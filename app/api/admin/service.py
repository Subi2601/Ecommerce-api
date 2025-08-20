from datetime import datetime
from fastapi import HTTPException # type: ignore
from api.admin.model import *

from api.ecommerce.model import *
from utils.hashing import hash_password, verify_password
from configuration.auth import create_token
from sqlalchemy import or_ # type: ignore
from fastapi.encoders import jsonable_encoder # type: ignore



def auth_login_service(db, request):
    get_auth = db.query(AuthUser).filter(AuthUser.email == request.email.lower()).first()

    if get_auth is None:
        raise HTTPException(status_code=400, detail={"message":"User not found.", "success": False})

    if not verify_password(request.password, get_auth.password):
        raise HTTPException(status_code=400, detail={"message":"Invalid password.", "success": False})


    generate_token = create_token(get_auth)
    get_token = db.query(AuthToken).filter(AuthToken.user_id == get_auth.id).first()
    if get_token is not None:    
        get_token.access_token = generate_token['access_token']
        get_token.user_token = generate_token['user_token']
        get_token.updated_at = datetime.now()
        get_token.updated_by = get_auth.id

        db.commit()
    get_logged_user_details = db.query(AuthUser, AuthToken.access_token).join(AuthToken, AuthToken.user_id == AuthUser.id).filter(or_(AuthUser.email == request.email.lower())).first()
    return jsonable_encoder(dict(get_logged_user_details._mapping))


def create_admin_user_service(db, request):
    with db.begin_nested():

        updated_user = AuthUser(
            user_name=request.user_name,
            email=request.email.lower(),
            phone_number=request.phone_number,
            password=hash_password(request.password),
            is_active=True,
            is_delete=False,
            is_superuser=False,
            created_at=datetime.now(),
        )
        db.add(updated_user)
        db.flush()

        updated_user.created_by = updated_user.id
        db.flush()

        generate_token = create_token(updated_user)
        updated_token = AuthToken(
            user_id=updated_user.id,
            access_token=generate_token['access_token'],
            user_token=generate_token['user_token'],
            updated_at=datetime.now(),
            updated_by=updated_user.id
        )
        db.add(updated_token)
        db.flush()

    db.commit()

    # Return updated user details with the token
    user_details = db.query(AuthUser, AuthToken.access_token).join(
        AuthToken, AuthToken.user_id == AuthUser.id
    ).filter(AuthUser.id == updated_user.id).first()

    return jsonable_encoder(dict(user_details._mapping))

def get_all_user_service(db, search, page, limit):
    query = []
    if search is not None:
        query.append(or_(AuthUser.user_name.ilike(f"%{search}%"), AuthUser.email.ilike(f"%{search}%"), AuthUser.phone_number.ilike(f"%{search}%")))

    users_query = (
        db.query(
            AuthUser
        )
        .filter(
            or_(*query),
            AuthUser.is_delete == False,
            AuthUser.is_active == True,
            AuthUser.is_superuser == False,
        )
        .order_by(AuthUser.created_at.desc())
    )
    total_users = users_query.count()
    users = users_query.offset((page - 1) * limit).limit(limit).all()

    return {
        "data": users,
        "total_records": total_users,
        "total_pages": (total_users - 1) // limit + 1,
        "page": page,
        "limit": limit
    }

def get_user_by_id_service(db, user_id):
    get_user = (
        db.query(AuthUser)
        .filter(AuthUser.id == user_id)
        .first()
    )

    if get_user is None:
        raise HTTPException(status_code=400, detail={"message": "User not found.", "success": False})

    return {
        "message": "User found successfully.",
        "data": get_user._asdict(),  
        "success": True
    }  

 

