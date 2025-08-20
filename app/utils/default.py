from api.admin.model import *
from configuration.auth import create_token
from configuration.db import SessionLocal
from datetime import datetime
from utils.hashing import hash_password


user_list = [
    {
        "user_name": "Admin",
        "email": "admin@gmail.com",
        "phone_number": "9876543210",
        "password": "Admin123!",
        "is_superuser": True,
    }
]


def create_default_user():
    db = SessionLocal()
    try:
        check_user = db.query(AuthUser).filter(AuthUser.is_superuser == True).first()
        if check_user is None:
            
            with db.begin_nested():
                for user in user_list:
                    create_user = AuthUser(
                        user_name=user['user_name'],
                        email=user['email'],
                        phone_number=user['phone_number'],
                        password=hash_password(user['password']),
                        is_superuser=user['is_superuser'],
                        is_active=True,
                        is_delete=False,
                        created_at=datetime.now()
                    )
                    db.add(create_user)
                    db.flush()

                    create_user.created_by = create_user.id
                    db.flush()
              
                    generate_token = create_token(create_user)
                    create_tok = AuthToken(
                        user_id=create_user.id,
                        access_token=generate_token['access_token'],
                        user_token=generate_token['user_token'],
                        created_at=datetime.now(),
                        updated_at=datetime.now(),
                        created_by=create_user.id,
                        updated_by=create_user.id
                    )
                    db.add(create_tok)
                    db.flush()



        db.commit()
        return 'Default data created successfully.'
    
    finally:
        db.close() 
