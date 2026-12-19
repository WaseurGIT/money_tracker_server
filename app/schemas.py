from pydantic import BaseModel, ConfigDict, EmailStr, Field
# from sqlalchemy import UUID
from uuid import UUID

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=6)
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
class UserResponse(BaseModel):
    id: UUID
    username: str
    email: EmailStr
    
    model_config = ConfigDict(from_attributes=True)