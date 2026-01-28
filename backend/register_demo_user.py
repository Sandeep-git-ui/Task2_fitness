"""
Script to register demo user via API
"""
import requests
import json

API_URL = "http://localhost:8000/api/auth/register"

demo_user_data = {
    "email": "demo@fitness.com",
    "username": "demo_user",
    "password": "password123"
}

try:
    print("Registering demo user via API...")
    response = requests.post(API_URL, json=demo_user_data)
    
    if response.status_code == 200:
        print("✅ Demo user registered successfully!")
        print("\nDemo Credentials:")
        print("  Email: demo@fitness.com")
        print("  Password: password123")
        print("\nUser details:")
        print(json.dumps(response.json(), indent=2))
    elif response.status_code == 400:
        error_detail = response.json().get("detail", "Unknown error")
        if "already registered" in error_detail.lower():
            print("ℹ️  Demo user already exists!")
            print("\nDemo Credentials:")
            print("  Email: demo@fitness.com")
            print("  Password: password123")
        else:
            print(f"❌ Error: {error_detail}")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        
except requests.exceptions.ConnectionError:
    print("❌ Could not connect to the API. Make sure the backend is running on http://localhost:8000")
except Exception as e:
    print(f"❌ Error: {e}")
