from sqlalchemy import Boolean, Column, Integer, String , ForeignKey, Date
from sqlalchemy.orm import relationship
from app.db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True)
    password_hash = Column(String,nullable=True)
    is_active = Column(Boolean, default=True)    
    phone = Column(String, nullable=True)
    gender = Column(String, nullable=True)
    birthday = Column(Date, nullable=True)
    address = Column(String, nullable=True)
    role = Column(String, default="user")  
    posts = relationship("Post", back_populates="owner", cascade="all, delete")