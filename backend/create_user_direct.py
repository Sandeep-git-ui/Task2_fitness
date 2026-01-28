"""
Direct database test to create demo user
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from app.database import SessionLocal, Base, engine
from app.models.models import User
from app.services.auth_service import get_password_hash

# Create all tables
print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables created")

db = SessionLocal()
try:
    # Check if demo user exists
    existing_user = db.query(User).filter(User.email == "demo@fitness.com").first()
    
    if existing_user:
        print("ℹ️  Demo user already exists, updating password...")
        existing_user.hashed_password = get_password_hash("password123")
        db.commit()
        print("✅ Demo user password updated!")
    else:
        print("Creating new demo user...")
        hashed_pw = get_password_hash("password123")
        print(f"Password hashed successfully: {hashed_pw[:50]}...")
        
        demo_user = User(
            email="demo@fitness.com",
            username="demo_user",
            hashed_password=hashed_pw,
            daily_step_goal=10000,
            daily_calorie_goal=500,
            is_active=True
        )
        
        db.add(demo_user)
        db.commit()
        db.refresh(demo_user)
        print(f"✅ Demo user created with ID: {demo_user.id}")
    
    print("\n✅ SUCCESS! Demo credentials:")
    print("   Email: demo@fitness.com")
    print("   Password: password123")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()
