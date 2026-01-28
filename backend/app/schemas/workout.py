"""
Pydantic schemas for workouts
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class WorkoutBase(BaseModel):
    date: datetime
    workout_type: str
    duration_minutes: int
    calories_burned: int
    step_count: Optional[int] = 0


class WorkoutCreate(WorkoutBase):
    pass


class WorkoutUpdate(BaseModel):
    date: Optional[datetime] = None
    workout_type: Optional[str] = None
    duration_minutes: Optional[int] = None
    calories_burned: Optional[int] = None
    step_count: Optional[int] = None


class Workout(WorkoutBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WorkoutPagination(BaseModel):
    total: int
    page: int
    page_size: int
    workouts: List[Workout]
