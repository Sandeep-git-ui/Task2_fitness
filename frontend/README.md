# Fitness Progress & Goal Optimization System - Frontend

A modern React-based frontend for tracking fitness progress and managing goals with beautiful visualizations.

## Features

- 🔐 **User Authentication** - Secure login and registration
- 📊 **Interactive Dashboard** - View weekly stats and trends
- 📈 **Data Visualization** - Beautiful charts using Recharts
- 💪 **Workout Logging** - Easy-to-use workout tracking
- 🎯 **Goal Management** - Set and update fitness goals
- 🤖 **Smart Recommendations** - AI-powered motivation messages
- 📱 **Responsive Design** - Works on all devices

## Tech Stack

- **Framework:** React 18 with Hooks
- **Build Tool:** Vite
- **Routing:** React Router v6
- **HTTP Client:** Axios
- **Charts:** Recharts
- **Styling:** Vanilla CSS with CSS Variables

## Project Structure

```
frontend/
├── public/
├── src/
│   ├── api/
│   │   └── axios.js          # Axios configuration
│   ├── components/
│   │   ├── Charts/
│   │   │   ├── StepsChart.jsx
│   │   │   └── CaloriesChart.jsx
│   │   ├── Navbar.jsx
│   │   ├── ProtectedRoute.jsx
│   │   └── ProgressCard.jsx
│   ├── context/
│   │   └── AuthContext.jsx   # Authentication state
│   ├── pages/
│   │   ├── Login.jsx
│   │   ├── Register.jsx
│   │   ├── Dashboard.jsx
│   │   ├── Workouts.jsx
│   │   └── Profile.jsx
│   ├── App.jsx               # Main app component
│   ├── main.jsx              # Entry point
│   └── index.css             # Global styles
├── package.json
├── vite.config.js
└── .env
```

## Setup Instructions

### 1. Prerequisites

- Node.js 16 or higher
- npm or yarn package manager

### 2. Installation

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
```

### 3. Environment Configuration

The `.env` file is already configured with default values:

```
VITE_API_URL=http://localhost:8000
```

If your backend runs on a different port, update this value.

### 4. Run the Application

```bash
# Start development server
npm run dev
```

The application will be available at:
- **Frontend:** http://localhost:5173

### 5. Build for Production

```bash
# Create production build
npm run build

# Preview production build
npm run preview
```

## Features Overview

### Authentication

- **Login:** Secure JWT-based authentication
- **Register:** Create new account with validation
- **Protected Routes:** Automatic redirect to login for unauthenticated users

### Dashboard

- **Weekly Stats:** Total steps, calories, workouts, and goal achievement
- **Trend Charts:** Visual representation of steps and calories over time
- **Recommendations:** Personalized motivation messages based on performance
- **Goal Optimization:** One-click goal adjustment based on weekly performance

### Workouts

- **Log Workouts:** Add new workouts with date, type, duration, calories, and steps
- **View History:** See all logged workouts in a beautiful grid
- **Delete Workouts:** Remove workouts you no longer want to track

### Profile

- **View Account Info:** See your username, email, and join date
- **Edit Goals:** Manually adjust your daily step and calorie goals
- **Goal Optimization Info:** Learn how the automatic goal adjustment works

## Design System

The app uses a comprehensive design system with:

- **Dark Theme:** Modern dark color scheme
- **CSS Variables:** Consistent colors, spacing, and typography
- **Responsive Grid:** Adapts to all screen sizes
- **Smooth Animations:** Hover effects and transitions
- **Gradient Accents:** Beautiful gradient highlights

### Color Palette

- **Primary:** Indigo (#6366f1)
- **Secondary:** Green (#10b981)
- **Accent:** Amber (#f59e0b)
- **Background:** Slate dark shades
- **Text:** Slate light shades

## API Integration

The frontend communicates with the backend API using Axios:

- **Base URL:** Configured via environment variable
- **Authentication:** JWT token in Authorization header
- **Error Handling:** Automatic redirect on 401 errors
- **Request Interceptor:** Adds auth token to all requests

## Components

### Reusable Components

- **ProgressCard:** Display statistics with icons and colors
- **StepsChart:** Line chart for step trends
- **CaloriesChart:** Line chart for calorie trends
- **Navbar:** Navigation with active link highlighting
- **ProtectedRoute:** Route guard for authenticated pages

### Pages

- **Login:** User authentication
- **Register:** New user registration
- **Dashboard:** Main overview with stats and charts
- **Workouts:** Workout logging and history
- **Profile:** User settings and goal management

## Development

### Code Organization

- **Components:** Reusable UI components
- **Pages:** Full page components
- **Context:** Global state management
- **API:** HTTP client configuration
- **Styles:** Component-specific CSS files

### State Management

- **AuthContext:** User authentication state
- **Local State:** Component-level state with useState
- **API Calls:** Data fetching with useEffect

## Troubleshooting

### Port Already in Use

```bash
# Use a different port
npm run dev -- --port 3000
```

### API Connection Issues

1. Ensure backend is running on http://localhost:8000
2. Check CORS configuration in backend
3. Verify `.env` file has correct API URL

### Build Errors

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT License - Feel free to use this project for learning and development!
