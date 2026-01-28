"""
Goals Router
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel
from ..database import get_db
from ..models import models
from ..utils import dependencies
from ..services import optimization_service

router = APIRouter(
    prefix="/api/goals",
    tags=["Goals"]
)


class GoalsUpdate(BaseModel):
    daily_step_goal: Optional[int] = None
    daily_calorie_goal: Optional[int] = None


@router.get("/")
def get_goals(current_user: models.User = Depends(dependencies.get_current_user)):
    """Get current user fitness goals"""
    return {
        "daily_step_goal": current_user.daily_step_goal,
        "daily_calorie_goal": current_user.daily_calorie_goal
    }


@router.put("/")
def update_goals(
    goals: GoalsUpdate,
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Manually update fitness goals"""
    if goals.daily_step_goal:
        current_user.daily_step_goal = goals.daily_step_goal
    
    if goals.daily_calorie_goal:
        current_user.daily_calorie_goal = goals.daily_calorie_goal
        
    db.commit()
    return {"message": "Goals updated successfully"}


@router.post("/optimize")
def optimize_goals(
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Trigger AI goal optimization algorithm"""
    result = optimization_service.optimize_user_goals(current_user, db)
    return result
