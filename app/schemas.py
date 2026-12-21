from datetime import datetime
from decimal import Decimal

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
    
class TransactionCreate(BaseModel):
    transaction_type: str
    transaction_title: str
    amount: Decimal = Field(gt=0)
    date: datetime
    category: str
    description: str | None = None
    
    
class TransactionResponse(BaseModel):
    id: UUID
    transaction_type: str
    transaction_title: str
    amount: Decimal
    date: datetime
    category: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)