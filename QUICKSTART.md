# 🚀 Quick Start Guide - Fitness Progress & Goal Optimization System

## ✅ Current Status

Your application is **READY TO USE**! All files have been created and dependencies are installed.

## 🎯 How to Run the Application

### Step 1: Start the Backend (Already Running ✅)

Your backend is already running! You should see it at:
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

If you need to restart it:
```bash
cd "C:\Users\sande\OneDrive\Desktop\Gtech\Fitness Progress & Goal Optimization\backend"
venv\Scripts\activate
uvicorn app.main:app --reload
```

### Step 2: Start the Frontend

Open a **new terminal** and run:
```bash
cd "C:\Users\sande\OneDrive\Desktop\Gtech\Fitness Progress & Goal Optimization\frontend"
npm run dev
```

The frontend will start at: **http://localhost:5173**

## 🔑 Login Credentials

- **Email:** demo@fitness.com
- **Password:** password123

## 📱 What You Can Do

### 1. Dashboard (Main Page)
- View weekly progress statistics
- See interactive charts for steps and calories
- Get personalized recommendations
- Click "Optimize Goals" to automatically adjust your fitness goals

### 2. Workouts Page
- Click "+ Add Workout" to log a new workout
- Fill in: Date, Type (Running/Cycling/etc), Duration, Calories, Steps
- View all your workouts in a grid
- Delete workouts you don't want

### 3. Profile Page
- View your account information
- Click "Edit Goals" to manually change your daily step and calorie goals
- Learn about how goal optimization works

## 🎨 Features

✅ **Authentication** - Secure login/register
✅ **Workout Logging** - Track all your fitness activities  
✅ **Analytics** - Weekly and monthly progress summaries
✅ **Smart Charts** - Visual trends for steps and calories
✅ **Goal Optimization** - AI adjusts goals based on performance:
   - ≥5 days achieved → +10% increase
   - ≤2 days achieved → -5% decrease
   - 3-4 days achieved → stay the same
✅ **Recommendations** - Personalized motivation messages
✅ **Dark Theme** - Beautiful modern UI
✅ **Responsive** - Works on all devices

## 🛠️ Project Structure

```
├── backend/          Python FastAPI server
│   ├── app/
│   │   ├── main.py           Main application
│   │   ├── routers/          API endpoints
│   │   ├── services/         Business logic
│   │   └── models/           Database models
│   └── seed_data.py          Demo data generator
│
└── frontend/         React application
    ├── src/
    │   ├── pages/            Login, Dashboard, Workouts, Profile
    │   ├── components/       Reusable UI components
    │   └── context/          Authentication state
    └── package.json
```

## 📊 API Endpoints

All available at http://localhost:8000/docs

**Authentication:**
- POST `/api/auth/register` - Create account
- POST `/api/auth/login` - Login
- GET `/api/auth/me` - Get user info

**Workouts:**
- POST `/api/workouts` - Log workout
- GET `/api/workouts` - Get all workouts
- DELETE `/api/workouts/{id}` - Delete workout

**Goals:**
- GET `/api/goals` - Get current goals
- PUT `/api/goals` - Update goals
- POST `/api/goals/optimize` - Auto-optimize

**Analytics:**
- GET `/api/analytics/weekly` - 7-day summary
- GET `/api/analytics/monthly` - 30-day summary
- GET `/api/analytics/trends` - Chart data

**Recommendations:**
- GET `/api/recommendations` - Get motivation messages

## 🐛 Troubleshooting

### Backend won't start?
```bash
cd backend
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend won't start?
```bash
cd frontend
npm install
npm run dev
```

### Can't login?
Run the seed data script:
```bash
cd backend
venv\Scripts\activate
python seed_data.py
```

## 📚 Documentation

- **Main README:** [README.md](README.md)
- **Backend README:** [backend/README.md](backend/README.md)
- **Frontend README:** [frontend/README.md](frontend/README.md)
- **Walkthrough:** Check the artifacts folder for detailed walkthrough

## 🎉 You're All Set!

1. Make sure backend is running (http://localhost:8000)
2. Start the frontend (`npm run dev`)
3. Open http://localhost:5173 in your browser
4. Login with demo@fitness.com / password123
5. Start tracking your fitness journey!

---

**Enjoy your fitness tracking app! 💪**
