from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    user_name: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=254)


class UserCreate(UserBase):
    password_hash: str = Field(min_length=8)
