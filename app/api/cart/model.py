import uuid
from configuration.db import Base
from sqlalchemy import Column, String, Integer, Boolean, DateTime, Float # type: ignore
from datetime import datetime


class UserCart(Base):
    __tablename__ = "cart"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    user_id = Column(String, nullable=False)
    product_id = Column(String, nullable=False)
    variant_id = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    product_price = Column(Float, nullable=False)
    total_price = Column(Float, nullable=False)
    is_selected = Column(Boolean, nullable=False, default=False)
    is_active = Column(Boolean, nullable=False, default=True)
    is_delete = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(DateTime, default=datetime.now(), nullable=False)
    created_by = Column(String,nullable=True)
    updated_by = Column(String,nullable=True)
