import uuid
from configuration.db import Base
from sqlalchemy import Column, String, Boolean, Text, Integer, DateTime, ForeignKey, Float # type: ignore
from sqlalchemy.orm import relationship
from datetime import datetime


class Product(Base):
    __tablename__ = "ecommerce_product"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    product_name = Column(String, nullable=False)  
    description = Column(Text, nullable=True)  
    is_active = Column(Boolean, default=True)  
    is_delete = Column(Boolean, default=False)  
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(DateTime, default=datetime.now(), nullable=False)
    created_by = Column(String, nullable=True)
    updated_by = Column(String, nullable=True)

    variants = relationship("ProductVariant", back_populates="productvariant")  # Variants for this product

class ProductVariant(Base):
    __tablename__ = "ecommerce_product_variant"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    product_id = Column(String, ForeignKey('ecommerce_product.id'), nullable=False) 
    variant_name = Column(String, nullable=False)  
    actual_price = Column(Float, nullable=False)
    product_price = Column(Float, nullable=False) 
    tax = Column(Float, nullable=False, default=0.0)
    discount = Column(Float, nullable=False, default=0.0)
    total_stock = Column(Integer, nullable=False, default=0) 
    is_active = Column(Boolean, default=True)
    is_delete = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(DateTime, default=datetime.now(), nullable=False)
    created_by = Column(String, nullable=True)
    updated_by = Column(String, nullable=True)

    productvariant = relationship("Product", back_populates="variants")  # Link to parent product
