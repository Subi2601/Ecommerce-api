from pydantic import BaseModel, model_validator # type: ignore
from typing import Optional, List
from fastapi import HTTPException # type: ignore


class ProductVariantSchema(BaseModel):
    variant_name: str
    actual_price: float
    actual_price: float
    tax: float = 0.0
    discount: float = 0.0
    total_stock: int = 0

    class Config:
        json_schema_extra = {
            "example": {
                "variant_name": "Variant A",
                "actual_price": 10.99,
                "actual_price": 9.99,
                "tax": 0.0,
                "discount": 0.0,
                "total_stock": 10
            }
        }

class ProductSchema(BaseModel):
    product_name: str
    description: Optional[str] = None
    variants: List[ProductVariantSchema] = []

    @model_validator(mode='before')
    def validate_variants(cls, values):
        variants = values.get('variants')
        if not variants or len(variants) == 0:
            raise HTTPException(status_code=400, detail={"message":"Variants are required.", "success": False})
        return values
    
    class config:
        json_schema_extra = {
            "example": {
                "product_name": "Product A",
                "description": "This is a product description.",
                "variants": [
                    {
                        "variant_name": "Variant A",
                        "actual_price": 10.99,
                        "actual_price": 9.99,
                        "tax": 0.0,
                        "discount": 0.0,
                        "total_stock": 10
                    }
                ]
            }
        }



class ProductUpdateVariantSchema(BaseModel):
    variant_name: Optional[str] = None
    actual_price: Optional[float] = None
    actual_price: Optional[float] = None
    tax: Optional[float] = None
    discount: Optional[float] = None
    total_stock: Optional[int] = None

    class Config:
        json_schema_extra = {
            "example": {
                "variant_name": "Variant A",
                "actual_price": 10.99,
                "actual_price": 9.99,
                "tax": 0.0,
                "discount": 0.0,
                "total_stock": 10
            }
        }

class ProductUpdateSchema(BaseModel):
    product_name: Optional[str] = None
    description: Optional[str] = None
    variants: List[ProductUpdateVariantSchema]

    class Config:
        json_schema_extra = {
            "example": {
                "product_name": "Product A",
                "description": "This is a product description.",
                "variants": [
                    {
                        "variant_name": "Variant A",
                        "actual_price": 10.99,
                        "actual_price": 9.99,
                        "tax": 0.0,
                        "discount": 0.0,
                        "total_stock": 10
                    }
                ]
            }
        }