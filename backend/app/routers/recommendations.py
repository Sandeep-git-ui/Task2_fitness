"""
Recommendations Router
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import models
from ..utils import dependencies
from ..services import recommendation_service

router = APIRouter(
    prefix="/api/recommendations",
    tags=["Recommendations"]
)


@router.get("/")
def get_recommendations(
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Get personalized motivation messages"""
    return recommendation_service.generate_recommendations(current_user, db)
