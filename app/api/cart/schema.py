from pydantic import BaseModel, Field # type: ignore


class CartRequest(BaseModel):
    product_id: str = Field(..., alias="product_id")
    quantity: int =  Field(..., alias="quantity")
    variant_id: str = Field(..., alias="variant_id")
    product_price: float = Field(..., alias="product_price")
    total_price: float = Field(..., alias="total_price")


    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "1",
                "variant_id": "1",
                "quantity": 2,
                "product_price": 200,
                "total_price": 400
            }
        }

class CartQuantityRequest(BaseModel):
    product_id: str = Field(..., alias="product_id")
    variant_id: str = Field(..., alias="variant_id")
    quantity: int =  Field(..., alias="quantity")
    product_price: float = Field(..., alias="product_price")

    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "1",
                "variant_id": "1",
                "quantity": 2,
                "product_price": 200
            }
        }