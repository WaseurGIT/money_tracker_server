import uuid
from sqlalchemy import Column, Integer, Numeric, String, Float, DateTime, Text, Uuid, ForeignKey
from .database import Base


class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Uuid, primary_key=True, index=True, default=uuid.uuid4)
    transaction_type = Column(String, nullable=False)
    transaction_title = Column(String, nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    date = Column(DateTime(timezone=True), nullable=False)
    category = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    user_id = Column(Uuid, ForeignKey("users.id"), nullable=False)  # Foreign key to the User model
    
    
class User(Base):
    __tablename__ = "users"
    
    id = Column(Uuid, primary_key=True, index=True, default=uuid.uuid4)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    
