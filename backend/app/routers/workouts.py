"""
Workouts Router
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db
from ..models import models
from ..schemas import workout as workout_schemas
from ..utils import dependencies

router = APIRouter(
    prefix="/api/workouts",
    tags=["Workouts"]
)


@router.post("/", response_model=workout_schemas.Workout)
def create_workout(
    workout: workout_schemas.WorkoutCreate,
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Log a new workout"""
    new_workout = models.Workout(
        **workout.model_dump(),
        user_id=current_user.id
    )
    
    db.add(new_workout)
    db.commit()
    db.refresh(new_workout)
    
    return new_workout


@router.get("/", response_model=workout_schemas.WorkoutPagination)
def get_workouts(
    page: int = 1,
    page_size: int = 20,
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Get all workouts for current user with pagination"""
    query = db.query(models.Workout).filter(models.Workout.user_id == current_user.id)
    
    # Calculate total and paginate
    total = query.count()
    workouts = query.order_by(models.Workout.date.desc()) \
                    .offset((page - 1) * page_size) \
                    .limit(page_size) \
                    .all()
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "workouts": workouts
    }


@router.delete("/{workout_id}")
def delete_workout(
    workout_id: int,
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a workout"""
    workout = db.query(models.Workout).filter(
        models.Workout.id == workout_id,
        models.Workout.user_id == current_user.id
    ).first()
    
    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout not found"
        )
        
    db.delete(workout)
    db.commit()
    
    return {"message": "Workout deleted successfully"}
