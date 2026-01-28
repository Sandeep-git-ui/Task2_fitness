"""
Seed Data Script
Populates the database with a demo user and sample workout data
"""
from datetime import datetime, timedelta
import random
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import models
from app.services.auth_service import get_password_hash

# Create tables
Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    try:
        # Check if demo user exists
        user = db.query(models.User).filter(models.User.email == "demo@fitness.com").first()
        if user:
            print("Demo user already exists.")
            return

        # Create Demo User
        demo_user = models.User(
            email="demo@fitness.com",
            username="GuestUser",
            hashed_password=get_password_hash("password123"),
            daily_step_goal=10000,
            daily_calorie_goal=500,
            created_at=datetime.utcnow() - timedelta(days=30)
        )
        db.add(demo_user)
        db.commit()
        db.refresh(demo_user)
        
        print(f"Created user: {demo_user.email}")

        # Generate 30 days of workouts
        workout_types = ["Running", "Cycling", "Gym", "Walking", "HIIT", "Yoga"]
        
        for i in range(30):
            date = datetime.utcnow() - timedelta(days=30-i)
            
            # Randomize stats around goals
            steps = int(random.gauss(10500, 2000))
            if steps < 0: steps = 1000
            
            calories = int(random.gauss(550, 150))
            if calories < 100: calories = 100
            
            duration = int(calories / 8) # rough estimate
            
            workout = models.Workout(
                user_id=demo_user.id,
                date=date,
                workout_type=random.choice(workout_types),
                duration_minutes=duration,
                calories_burned=calories,
                step_count=steps
            )
            db.add(workout)
        
        db.commit()
        print("Successfully seeded 30 days of sample data!")
        
    except Exception as e:
        print(f"Error seeding data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
