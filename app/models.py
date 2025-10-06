"""SQLAlchemy models for database tables."""
from sqlalchemy import Column, Integer, String, DateTime, func
from .database import Base

class User(Base):
    """User model representing a user table."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Added later via migration
    phone_number = Column(String, nullable=True)
    address = Column(String, nullable=True)
