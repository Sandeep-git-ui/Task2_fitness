"""
Goal Optimization Service
"""
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy.orm import Session
from ..models import models


def optimize_user_goals(user: models.User, db: Session):
    """
    Optimize goals based on last 7 days performance:
    - Achieved >= 5 days: Increase by 10%
    - Achieved <= 2 days: Decrease by 5%
    - Else: Keep same
    """
    # Get last 7 days of workouts
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    workouts = db.query(models.Workout).filter(
        models.Workout.user_id == user.id,
        models.Workout.date >= seven_days_ago
    ).all()
    
    if not workouts:
        return {"message": "Not enough data to optimize goals", "optimized": False}
        
    # Convert to DataFrame
    data = [{
        "date": w.date.date(),
        "steps": w.step_count,
        "calories": w.calories_burned
    } for w in workouts]
    
    df = pd.DataFrame(data)
    
    # Group by date to handle multiple workouts per day
    daily_stats = df.groupby('date').sum()
    
    # Calculate achievement
    days_steps_achieved = sum(daily_stats['steps'] >= user.daily_step_goal)
    days_calories_achieved = sum(daily_stats['calories'] >= user.daily_calorie_goal)
    
    # Decision Logic (Use average achievement)
    avg_days_achieved = (days_steps_achieved + days_calories_achieved) / 2
    
    message = "Goals kept the same."
    optimized = False
    
    if avg_days_achieved >= 5:
        # Increase by 10%
        user.daily_step_goal = int(user.daily_step_goal * 1.10)
        user.daily_calorie_goal = int(user.daily_calorie_goal * 1.10)
        message = "Consistent progress! Goals increased by 10%."
        optimized = True
        
    elif avg_days_achieved <= 2:
        # Decrease by 5%
        user.daily_step_goal = int(user.daily_step_goal * 0.95)
        user.daily_calorie_goal = int(user.daily_calorie_goal * 0.95)
        message = "Let's build consistency. Goals adjusted by -5%."
        optimized = True
        
    if optimized:
        db.commit()
        
    return {
        "message": message,
        "optimized": optimized,
        "new_step_goal": user.daily_step_goal,
        "new_calorie_goal": user.daily_calorie_goal
    }
