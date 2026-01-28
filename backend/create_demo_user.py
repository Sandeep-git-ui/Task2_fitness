"""
Script to create a demo user in the database
"""
import sys
from pathlib import Path

# Add the parent directory to the path so we can import app modules
sys.path.insert(0, str(Path(__file__).parent))

from app.database import SessionLocal, engine, Base
from app.models.models import User
from app.services.auth_service import get_password_hash

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

def create_demo_user():
    """Create or update the demo user"""
    db = SessionLocal()
    try:
        # Check if demo user already exists
        demo_user = db.query(User).filter(User.email == "demo@fitness.com").first()
        
        if demo_user:
            print("Demo user already exists. Updating password...")
            demo_user.hashed_password = get_password_hash("password123")
            db.commit()
            print("✅ Demo user password updated successfully!")
        else:
            print("Creating new demo user...")
            # Create the demo user
            hashed_password = get_password_hash("password123")
            new_user = User(
                email="demo@fitness.com",
                username="demo_user",
                hashed_password=hashed_password,
                daily_step_goal=10000,
                daily_calorie_goal=500,
                is_active=True
            )
            
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            print("✅ Demo user created successfully!")
        
        print("\nDemo Credentials:")
        print("  Email: demo@fitness.com")
        print("  Password: password123")
        
    except Exception as e:
        print(f"❌ Error creating demo user: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_demo_user()
