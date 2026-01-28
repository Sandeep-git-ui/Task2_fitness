"""
Analytics Service using Pandas
"""
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy.orm import Session
from ..models import models


def get_analytics_data(user_id: int, db: Session, days: int = 30):
    """Fetch raw workout data for analytics"""
    start_date = datetime.utcnow() - timedelta(days=days)
    workouts = db.query(models.Workout).filter(
        models.Workout.user_id == user_id,
        models.Workout.date >= start_date
    ).all()
    
    if not workouts:
        return pd.DataFrame()
        
    data = [{
        "date": w.date.date(),
        "steps": w.step_count,
        "calories": w.calories_burned,
        "duration": w.duration_minutes
    } for w in workouts]
    
    df = pd.DataFrame(data)
    df['date'] = pd.to_datetime(df['date'])
    return df


def get_weekly_summary(user_id: int, db: Session, user_goals):
    """Get summarized stats for the last 7 days"""
    df = get_analytics_data(user_id, db, days=7)
    
    if df.empty:
        return {
            "total_steps": 0,
            "total_calories": 0,
            "total_workouts": 0,
            "days_achieved": 0
        }
        
    summary = {
        "total_steps": int(df['steps'].sum()),
        "average_daily_steps": int(df['steps'].sum() / 7),
        "total_calories": int(df['calories'].sum()),
        "average_daily_calories": int(df['calories'].sum() / 7),
        "total_workouts": len(df),
        "total_duration_minutes": int(df['duration'].sum())
    }
    
    # Calculate goal achievement
    daily_stats = df.groupby('date').sum()
    achieved = 0
    for _, row in daily_stats.iterrows():
        if row['steps'] >= user_goals.daily_step_goal and row['calories'] >= user_goals.daily_calorie_goal:
            achieved += 1
            
    summary["days_achieved"] = achieved
    return summary


def get_trend_data(user_id: int, db: Session, days: int = 14):
    """Get time-series data for charts"""
    df = get_analytics_data(user_id, db, days=days)
    
    if df.empty:
        return {"dates": [], "steps": [], "calories": []}
    
    # Group by date and sum
    df_grouped = df.groupby('date').sum().reset_index()
    
    # Create complete date range
    end_date = datetime.utcnow().date()
    start_date = end_date - timedelta(days=days-1)
    date_range = pd.date_range(start=start_date, end=end_date)
    
    # Reindex to include missing dates with 0
    df_grouped.set_index('date', inplace=True)
    df_grouped = df_grouped.reindex(date_range, fill_value=0)
    
    return {
        "dates": df_grouped.index.astype(str).tolist(),
        "steps": df_grouped['steps'].tolist(),
        "calories": df_grouped['calories'].tolist()
    }
