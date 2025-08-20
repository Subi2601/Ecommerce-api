# app/auth.py
from datetime import datetime, timedelta
import jwt # type: ignore
from fastapi import Depends, HTTPException, Request # type: ignore
from fastapi.security import HTTPBearer # type: ignore
from configuration.env import Config
from configuration.db import SessionLocal
from api.admin.model import * # type: ignore
from configuration.db import get_db # type: ignore
from pydantic import ValidationError



auth_scheme = HTTPBearer(scheme_name='Authorization')  # authorization security
def create_token(user_data: AuthUser):

    # Define the expiration time of the token
    access_expire = datetime.utcnow() + timedelta(hours=4)
    user_expire = datetime.utcnow() + timedelta(hours=4)

    # Define the token
    access_token = {
        "exp": access_expire,
        "user_id": user_data.id,
        "is_superuser": user_data.is_superuser
    }

    user_token = {
        "exp": user_expire,
        "user_id": user_data.id,
        "is_superuser": user_data.is_superuser,
    }

    # Ensure that the algorithm is obtained as a string, not a list
    algorithm = Config.get("algorithm")

    # Ensure that the key is obtained as a string
    key = Config.get("access_token_secret")

    # Create the token
    access_token_data = jwt.encode(
        payload=access_token, key=key, algorithm=algorithm)
    user_token_data = jwt.encode(
        payload=user_token, key=key, algorithm=algorithm)

    token = {
        "access_token": access_token_data,
        "user_token": user_token_data
    }
    # Return the token
    return token

def validate_admin_token(http_authorization_credentials=Depends(auth_scheme)):  # verify token
    """Decode JWT token to verify validate_token"""
    try:
        print(http_authorization_credentials.credentials,'-------->http_authorization_credentials')
        payload = jwt.decode(http_authorization_credentials.credentials,
                             Config.get("access_token_secret"), algorithms=[Config.get("algorithm")])
        print(payload,'-------->payload')
        db = SessionLocal()
        check_token = db.query(AuthToken).filter(AuthToken.user_id == payload.get('user_id')).first()
        if check_token is None:
            raise HTTPException(status_code=403, detail={"message": "Invalid token.", "success": False})

        # Manually check token expiration
        exp_timestamp = payload.get("exp")
        if exp_timestamp:
            exp_datetime = datetime.utcfromtimestamp(exp_timestamp)  # Convert to datetime
            if datetime.utcnow() >= exp_datetime:
                raise HTTPException(
                    status_code=403,
                    detail={"message": "Token has expired.", "success": False}
                )
    
        if payload.get('is_superuser') == True:
            return payload
        else:
            raise HTTPException(status_code=403, detail={
                                "message": "Access denied.", "success": False})

    except (jwt.PyJWTError, ValidationError):
        raise HTTPException(status_code=403, detail={"message":f"token is invalid", "success":False})

def validate_user_token(http_authorization_credentials=Depends(auth_scheme)):  # verify token
    """Decode JWT token to verify validate_token"""
    try:
        
        payload = jwt.decode(http_authorization_credentials.credentials,
                             Config.get("access_token_secret"), algorithms=[Config.get("algorithm")])
        db = SessionLocal()
        check_token = db.query(AuthToken).filter(AuthToken.user_id == payload.get('user_id')).first()
        if check_token is None:
            raise HTTPException(status_code=403, detail={"message": "Invalid token.", "success": False})
        # Manually check token expiration
        exp_timestamp = payload.get("exp")
        if exp_timestamp:
            exp_datetime = datetime.utcfromtimestamp(exp_timestamp)  # Convert to datetime
            if datetime.utcnow() >= exp_datetime:
                raise HTTPException(
                    status_code=403,
                    detail={"message": "Token has expired.", "success": False}
                )
        if payload.get('is_superuser') == False and (payload.get('is_main_user') == True or payload.get('is_main_user') == False):
            return payload
        else:
            raise HTTPException(status_code=403, detail={
                                "message": "Access denied.", "success": False})

    except (jwt.PyJWTError, ValidationError):
        raise HTTPException(status_code=403, detail={"message":f"token is invalid", "success":False})

def validate_token(http_authorization_credentials=Depends(auth_scheme)):  # verify token
    """Decode JWT token to verify validate_token"""
    try:
        payload = jwt.decode(http_authorization_credentials.credentials,
                             Config.get("access_token_secret"), algorithms=[Config.get("algorithm")])
        db = SessionLocal()
        check_token = db.query(AuthToken).filter(AuthToken.user_id == payload.get('user_id')).first()
        if check_token is None:
            raise HTTPException(status_code=403, detail={"message": "Invalid token.", "success": False})
        # Manually check token expiration
        exp_timestamp = payload.get("exp")
        if exp_timestamp:
            exp_datetime = datetime.utcfromtimestamp(exp_timestamp)  # Convert to datetime
            if datetime.utcnow() >= exp_datetime:
                raise HTTPException(
                    status_code=403,
                    detail={"message": "Token has expired.", "success": False}
                )
        return payload

    except (jwt.PyJWTError, ValidationError):
        raise HTTPException(status_code=403, detail={"message":f"token is invalid", "success":False})

    # except (jwt.PyJWTError, ValidationError):
    #     raise HTTPException(status_code=403, detail={"message":f"token is invalid", "success":False})
