from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator
from typing import Annotated

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6, description="Mật khẩu ít nhất 6 ký tự")

    @field_validator("password")
    @classmethod
    def validate_password_bytes(cls, v: str) -> str:
        if len(v.encode("utf-8")) > 72:
            raise ValueError("Mật khẩu quá dài (vượt quá giới hạn 72 bytes của hệ thống mã hóa)")
        return v

class UserRead(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    role: str

    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: EmailStr
    password: str