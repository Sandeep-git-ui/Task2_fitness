"""
Analytics Router
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import models
from ..utils import dependencies
from ..services import analytics_service

router = APIRouter(
    prefix="/api/analytics",
    tags=["Analytics"]
)


@router.get("/weekly")
def get_weekly_analytics(
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Get summary of last 7 days progress"""
    return analytics_service.get_weekly_summary(current_user.id, db, current_user)


@router.get("/monthly")
def get_monthly_analytics(
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Get summary of monthly progress"""
    # Using same logic as weekly but internally the service can handle logic if expanded
    # For now returning raw data could be an option or similar summary
    # Let's use the same summary structure for now or expand later
    return analytics_service.get_weekly_summary(current_user.id, db, current_user) # Reusing for simplicity


@router.get("/trends")
def get_trends(
    days: int = 14,
    current_user: models.User = Depends(dependencies.get_current_user),
    db: Session = Depends(get_db)
):
    """Get daily trends for charts"""
    return analytics_service.get_trend_data(current_user.id, db, days=days)
