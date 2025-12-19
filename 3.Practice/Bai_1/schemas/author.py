from typing import Optional
from pydantic import BaseModel, EmailStr, Field

class AuthorBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    bio: Optional[str] = Field(None, max_length=255)

class AuthorCreate(AuthorBase):
    pass

class AuthorUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    bio: Optional[str] = Field(None, max_length=255)

class AuthorResponse(AuthorBase):
    id: int

    model_config = {"from_attributes": True}