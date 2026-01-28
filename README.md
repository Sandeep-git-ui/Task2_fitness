# Fitness Progress & Goal Optimization System

A complete full-stack web application for tracking fitness progress and optimizing goals using AI-powered analytics.

## 🌟 Features

- **User Authentication** - Secure JWT-based registration and login
- **Workout Logging** - Track workouts with date, type, duration, calories, and steps
- **Progress Analytics** - Weekly and monthly summaries using Pandas
- **Goal Optimization** - Automatic goal adjustment based on performance (±10%/5%)
- **Smart Recommendations** - Personalized motivation messages based on trends
- **Interactive Dashboard** - Beautiful charts and statistics
- **Responsive Design** - Works on desktop, tablet, and mobile

## 🛠️ Tech Stack

### Backend
- **Framework:** FastAPI
- **Database:** SQLite with SQLAlchemy ORM
- **Authentication:** JWT with bcrypt
- **Analytics:** Pandas
- **Validation:** Pydantic

### Frontend
- **Framework:** React 18 with Hooks
- **Build Tool:** Vite
- **Routing:** React Router v6
- **HTTP Client:** Axios
- **Charts:** Recharts
- **Styling:** Vanilla CSS

## 📁 Project Structure

```
Fitness Progress & Goal Optimization/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routers/
│   │   ├── services/
│   │   └── utils/
│   ├── seed_data.py
│   ├── requirements.txt
│   ├── .env
│   └── README.md
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   ├── .env
│   └── README.md
└── README.md (this file)
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Seed sample data (optional)
python seed_data.py

# Run the server
uvicorn app.main:app --reload
```

Backend will be available at: **http://localhost:8000**

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at: **http://localhost:5173**

### Demo Credentials

After running `seed_data.py`, you can login with:
- **Email:** demo@fitness.com
- **Password:** password123
- **Sample Data:** 30 days of workouts pre-loaded

## 📊 Goal Optimization Algorithm

The system automatically adjusts goals based on weekly performance:

- **≥5 days achieved:** Increase goals by 10% 📈
- **≤2 days achieved:** Decrease goals by 5% 📉
- **3-4 days achieved:** Keep goals the same ➡️

## 🎯 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user info

### Workouts
- `POST /api/workouts` - Log new workout
- `GET /api/workouts` - Get workouts (paginated)
- `GET /api/workouts/{id}` - Get specific workout
- `PUT /api/workouts/{id}` - Update workout
- `DELETE /api/workouts/{id}` - Delete workout

### Goals
- `GET /api/goals` - Get current goals
- `PUT /api/goals` - Update goals manually
- `POST /api/goals/optimize` - Trigger goal optimization

### Analytics
- `GET /api/analytics/weekly` - Weekly progress summary
- `GET /api/analytics/monthly` - Monthly progress summary
- `GET /api/analytics/trends` - Trend data for charts

### Recommendations
- `GET /api/recommendations` - Get personalized recommendations
- `GET /api/recommendations/insights` - Get workout insights

## 📱 Application Features

### Dashboard
- Weekly progress cards (steps, calories, workouts, goal achievement)
- Interactive line charts for trends
- Personalized motivation messages
- One-click goal optimization

### Workouts
- Easy workout logging form
- Grid view of recent workouts
- Delete functionality

### Profile
- View account information
- Edit fitness goals
- Goal optimization explanation

## 🔒 Security

- JWT token authentication
- Password hashing with bcrypt
- Protected API routes
- CORS configuration
- Input validation with Pydantic

## 🎨 Design

- Modern dark theme
- Gradient accents
- Smooth animations
- Responsive grid layouts
- Mobile-friendly

## 📝 Environment Variables

### Backend (.env)
```
DATABASE_URL=sqlite:///./fitness.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## 🧪 Testing

### Backend
```bash
# Start server
uvicorn app.main:app --reload

# Access interactive API docs
http://localhost:8000/docs
```

### Frontend
```bash
# Start dev server
npm run dev

# Build for production
npm run build
```

## 📚 Documentation

- Backend API docs: http://localhost:8000/docs
- Backend README: [backend/README.md](backend/README.md)
- Frontend README: [frontend/README.md](frontend/README.md)

## 🤝 Contributing

This is a learning project. Feel free to fork and modify!

## 📄 License

MIT License - Free to use for learning and development

## 🎓 Learning Outcomes

This project demonstrates:
- Full-stack development with React and FastAPI
- JWT authentication implementation
- RESTful API design
- Database modeling with SQLAlchemy
- Data analysis with Pandas
- State management in React
- Responsive UI design
- Chart visualization with Recharts

## 🐛 Troubleshooting

### Backend Issues
- Ensure Python virtual environment is activated
- Check if port 8000 is available
- Verify database file permissions

### Frontend Issues
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`
- Check if port 5173 is available
- Verify backend is running and accessible

### Connection Issues
- Ensure CORS is configured correctly in backend
- Check API URL in frontend .env file
- Verify network firewall settings

## 📞 Support

For issues or questions, please check:
1. Backend README for backend-specific issues
2. Frontend README for frontend-specific issues
3. API documentation at /docs endpoint

---

**Built with ❤️ for fitness enthusiasts and developers**
