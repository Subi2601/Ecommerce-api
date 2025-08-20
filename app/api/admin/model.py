import uuid
from configuration.db import Base
from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Float,Integer # type: ignore
from sqlalchemy.orm import relationship # type: ignore
from datetime import datetime


class AuthUser(Base):
    __tablename__ = "auth_user"

    id = Column(String,primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_name = Column(String, index=True, nullable=True)
    phone_number = Column(String, index=True, nullable=True)
    email = Column(String, index=True, nullable=True)
    password = Column(String, nullable=True)
    is_superuser = Column(Boolean, default=False)         
    is_active = Column(Boolean, default=True)
    is_delete = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    created_by = Column(String,nullable=True)

    tokens = relationship('AuthToken', back_populates='user')

class AuthToken(Base):
    __tablename__ = "auth_token"

    id = Column(String,primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String, ForeignKey('auth_user.id'), nullable=False)
    access_token = Column(String, nullable=False)
    user_token = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(DateTime, default=datetime.now(), nullable=False)
    created_by = Column(String,nullable=True)
    updated_by = Column(String,nullable=True)

    user = relationship('AuthUser', back_populates='tokens')
