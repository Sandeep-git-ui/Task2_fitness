"""
SQLAlchemy models for the application
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class User(Base):
    """User model for authentication and profile"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Fitness Goals
    daily_step_goal = Column(Integer, default=10000)
    daily_calorie_goal = Column(Integer, default=500)
    
    # Relationships
    workouts = relationship("Workout", back_populates="user", cascade="all, delete-orphan")


class Workout(Base):
    """Workout model for tracking fitness activities"""
    __tablename__ = "workouts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    date = Column(DateTime, default=datetime.utcnow, index=True)
    workout_type = Column(String)  # Running, Cycling, Gym, etc.
    duration_minutes = Column(Integer)
    calories_burned = Column(Integer)
    step_count = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="workouts")
