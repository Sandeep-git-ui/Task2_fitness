"""
Recommendation Service
Generates personalized motivation messages
"""
from sqlalchemy.orm import Session
from ..models import models
from .analytics_service import get_analytics_data

def generate_recommendations(user: models.User, db: Session):
    """Generate 5 personalized recommendations based on data"""
    df = get_analytics_data(user.id, db, days=14)
    recommendations = []
    
    if df.empty:
        return {
            "recommendations": [
                "Welcome! Start by logging your first workout today.",
                "Consistency is key. Try to set a routine.",
                "Hydration helps performance. Drink water!",
                "Start with small goals and build up.",
                "Track every activity, even a 10-minute walk."
            ]
        }
        
    # Analyze trends
    steps_trend = df.groupby('date')['steps'].sum()
    
    # 1. Consistency Check
    days_active = len(steps_trend[steps_trend > 0])
    if days_active >= 10:
        recommendations.append("You're on a roll! Keep up the amazing consistency! 🔥")
    elif days_active < 3:
        recommendations.append("Try to find 15 mins a day to move. Every bit counts! 🌱")
        
    # 2. Goal Achievement
    last_steps = steps_trend.iloc[-1] if not steps_trend.empty else 0
    if last_steps >= user.daily_step_goal:
        recommendations.append("Great job hitting your step goal yesterday! Keep it up.")
    else:
        diff = user.daily_step_goal - last_steps
        recommendations.append(f"You were {int(diff)} steps away yesterday. You can crush it today!")
        
    # 3. Variety
    workout_types = df['workout_type'] if 'workout_type' in df.columns else []
    unique_types = len(set(workout_types)) if not df.empty else 0
    if unique_types > 2:
        recommendations.append("Love the variety in your workouts! Great for overall fitness.")
    else:
        recommendations.append("Consider measuring a new activity like Yoga or Swimming for recovery.")
        
    # Fill remaining
    defaults = [
        "Rest and recovery are just as important as training.",
        "Ensure you're getting enough protein for muscle recovery.",
        "Sleep is your best performance enhancer.",
        "Listen to your body to prevent injury."
    ]
    
    for msg in defaults:
        if len(recommendations) < 5:
            recommendations.append(msg)
            
    return {"recommendations": recommendations[:5]}
