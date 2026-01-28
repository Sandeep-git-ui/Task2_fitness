"""
Test script to debug the registration issue
"""
import sys
from pathlib import Path

# Add the parent directory to the path
sys.path.insert(0, str(Path(__file__).parent))

print("Testing imports...")
try:
    from app.services.auth_service import get_password_hash, verify_password
    print("✅ auth_service imported successfully")
    
    # Test password hashing
    print("\nTesting password hashing...")
    test_password = "password123"
    hashed = get_password_hash(test_password)
    print(f"✅ Password hashed: {hashed[:50]}...")
    
    # Test password verification
    print("\nTesting password verification...")
    is_valid = verify_password(test_password, hashed)
    print(f"✅ Password verification: {is_valid}")
    
    if is_valid:
        print("\n✅ All tests passed! bcrypt is working correctly.")
    else:
        print("\n❌ Password verification failed!")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
