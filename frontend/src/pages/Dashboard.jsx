/**
 * Dashboard Page - Main overview of fitness progress
 */
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';
import ProgressCard from '../components/ProgressCard';
import StepsChart from '../components/Charts/StepsChart';
import CaloriesChart from '../components/Charts/CaloriesChart';
import './Dashboard.css';

const Dashboard = () => {
    const { user, updateUser } = useAuth();
    const navigate = useNavigate();
    const [loading, setLoading] = useState(true);
    const [weeklyData, setWeeklyData] = useState(null);
    const [trendData, setTrendData] = useState(null);
    const [recommendations, setRecommendations] = useState([]);
    const [optimizing, setOptimizing] = useState(false);

    useEffect(() => {
        fetchDashboardData();
    }, []);

    const fetchDashboardData = async () => {
        try {
            setLoading(true);

            // Fetch weekly analytics
            const weeklyResponse = await api.get('/api/analytics/weekly');
            setWeeklyData(weeklyResponse.data);

            // Fetch trend data for charts
            const trendResponse = await api.get('/api/analytics/trends?days=14');
            setTrendData(trendResponse.data);

            // Fetch recommendations
            const recsResponse = await api.get('/api/recommendations');
            setRecommendations(recsResponse.data.recommendations || []);

        } catch (error) {
            console.error('Error fetching dashboard data:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleOptimizeGoals = async () => {
        try {
            setOptimizing(true);
            const response = await api.post('/api/goals/optimize');

            if (response.data.optimized) {
                // Update user data with new goals
                const userResponse = await api.get('/api/auth/me');
                updateUser(userResponse.data);

                // Refresh dashboard
                await fetchDashboardData();

                alert(response.data.message);
            } else {
                alert(response.data.message);
            }
        } catch (error) {
            console.error('Error optimizing goals:', error);
            alert('Failed to optimize goals');
        } finally {
            setOptimizing(false);
        }
    };

    if (loading) {
        return (
            <div className="loading-container">
                <div className="spinner"></div>
            </div>
        );
    }

    return (
        <div className="dashboard">
            <div className="container">
                <div className="dashboard-header">
                    <div>
                        <h1>Welcome back, {user?.username}! 👋</h1>
                        <p className="text-muted">Here's your fitness progress overview</p>
                    </div>
                    <div className="dashboard-actions">
                        <button
                            onClick={() => navigate('/workouts')}
                            className="btn btn-primary"
                        >
                            + Add Workout
                        </button>
                        <button
                            onClick={handleOptimizeGoals}
                            className="btn btn-secondary"
                            disabled={optimizing}
                        >
                            {optimizing ? 'Optimizing...' : '🎯 Optimize Goals'}
                        </button>
                    </div>
                </div>

                {/* Current Goals */}
                <div className="goals-section">
                    <h2>Current Goals</h2>
                    <div className="grid grid-2">
                        <div className="goal-card">
                            <span className="goal-icon">👟</span>
                            <div>
                                <div className="goal-label">Daily Steps</div>
                                <div className="goal-value">{user?.daily_step_goal?.toLocaleString()}</div>
                            </div>
                        </div>
                        <div className="goal-card">
                            <span className="goal-icon">🔥</span>
                            <div>
                                <div className="goal-label">Daily Calories</div>
                                <div className="goal-value">{user?.daily_calorie_goal?.toLocaleString()}</div>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Weekly Progress Cards */}
                <div className="stats-section">
                    <h2>Weekly Progress (Last 7 Days)</h2>
                    <div className="grid grid-4">
                        <ProgressCard
                            title="Total Steps"
                            value={weeklyData?.total_steps?.toLocaleString() || '0'}
                            icon="👟"
                            color="primary"
                            subtitle={`Avg: ${weeklyData?.average_daily_steps?.toLocaleString() || 0}/day`}
                        />
                        <ProgressCard
                            title="Total Calories"
                            value={weeklyData?.total_calories?.toLocaleString() || '0'}
                            icon="🔥"
                            color="secondary"
                            subtitle={`Avg: ${weeklyData?.average_daily_calories?.toLocaleString() || 0}/day`}
                        />
                        <ProgressCard
                            title="Workouts"
                            value={weeklyData?.total_workouts || 0}
                            icon="💪"
                            color="accent"
                            subtitle={`${weeklyData?.total_duration_minutes || 0} minutes`}
                        />
                        <ProgressCard
                            title="Goal Achievement"
                            value={weeklyData?.days_achieved || 0}
                            unit="/7 days"
                            icon="🎯"
                            color="primary"
                            subtitle={`${Math.round(((weeklyData?.days_achieved || 0) / 7) * 100)}%`}
                        />
                    </div>
                </div>

                {/* Charts */}
                <div className="charts-section">
                    <h2>Trends (Last 14 Days)</h2>
                    <div className="grid grid-2">
                        <div className="card">
                            <StepsChart data={trendData || { dates: [], steps: [] }} />
                        </div>
                        <div className="card">
                            <CaloriesChart data={trendData || { dates: [], calories: [] }} />
                        </div>
                    </div>
                </div>

                {/* Recommendations */}
                {recommendations.length > 0 && (
                    <div className="recommendations-section">
                        <h2>Personalized Recommendations</h2>
                        <div className="recommendations-grid">
                            {recommendations.map((rec, index) => (
                                <div key={index} className="recommendation-card">
                                    <p>{rec}</p>
                                </div>
                            ))}
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
};

export default Dashboard;
