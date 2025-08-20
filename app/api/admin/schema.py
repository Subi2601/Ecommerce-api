from pydantic import BaseModel, Field, EmailStr, model_validator # type: ignore
from fastapi import HTTPException # type: ignore

class AuthUserCreate(BaseModel):
    user_name: str = Field(..., description="A valid user name address.")
    email: EmailStr = Field(..., description="A valid email address.")
    phone_number: str = Field(..., description="A 10-digit phone number.")
    password: str = Field(..., description="Password between 8 and 16 characters.")
    confirm_password: str = Field(..., description="Confirm Password between 8 and 16 characters.")

    @model_validator(mode="before")
    def validate_data(cls, values):
        # Validate username                                                                        
        try:
            if values["user_name"] == "" or values["user_name"] == None:
                raise ValueError("User name cannot be empty.")

            if values["email"] == "" or values["email"] == None:
                raise ValueError("Email cannot be empty.")

            if values["phone_number"] == "" or values["phone_number"] == None:
                raise ValueError("Phone number cannot be empty.")
            
            return values
        except ValueError as e:
            raise HTTPException(status_code=400, detail={"message":str(e),"success":False})

    class Config:
        json_schema_extra = {
            "example": {
                "user_name": "Subi",
                "email": "subalakshmi2601@gmail.com",
                "phone_number": "9876543211",
                "password": "User@123",
                "confirm_password": "User@123"
            }
        }

class AuthLoginSchema(BaseModel):
    email: EmailStr = Field(..., description="Admin or User email.")
    password: str = Field(..., description="Password between 8 and 16 characters.")

    class Config:
        json_schema_extra = {
            "example": {
                "email": "test@gmail.com",
                "password": "Admin123!"
            }
        }