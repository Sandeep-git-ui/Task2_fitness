/**
 * Profile Page - View and update user goals
 */
import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';
import './Profile.css';

const Profile = () => {
    const { user, updateUser } = useAuth();
    const [editing, setEditing] = useState(false);
    const [formData, setFormData] = useState({
        daily_step_goal: user?.daily_step_goal || 10000,
        daily_calorie_goal: user?.daily_calorie_goal || 500,
    });
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const [loading, setLoading] = useState(false);

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: parseInt(e.target.value),
        });
        setError('');
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setSuccess('');
        setLoading(true);

        // Validation
        if (formData.daily_step_goal <= 0 || formData.daily_calorie_goal <= 0) {
            setError('Goals must be positive numbers');
            setLoading(false);
            return;
        }

        try {
            await api.put('/api/goals', formData);

            // Update user data
            const userResponse = await api.get('/api/auth/me');
            updateUser(userResponse.data);

            setSuccess('Goals updated successfully!');
            setEditing(false);
        } catch (error) {
            setError(error.response?.data?.detail || 'Failed to update goals');
        } finally {
            setLoading(false);
        }
    };

    const handleCancel = () => {
        setFormData({
            daily_step_goal: user?.daily_step_goal || 10000,
            daily_calorie_goal: user?.daily_calorie_goal || 500,
        });
        setEditing(false);
        setError('');
    };

    return (
        <div className="profile-page">
            <div className="container">
                <div className="page-header">
                    <div>
                        <h1>Profile Settings ⚙️</h1>
                        <p className="text-muted">Manage your account and fitness goals</p>
                    </div>
                </div>

                {error && <div className="alert alert-error">{error}</div>}
                {success && <div className="alert alert-success">{success}</div>}

                <div className="profile-grid">
                    {/* User Info Card */}
                    <div className="card">
                        <h2>Account Information</h2>
                        <div className="info-group">
                            <label>Username</label>
                            <div className="info-value">{user?.username}</div>
                        </div>
                        <div className="info-group">
                            <label>Email</label>
                            <div className="info-value">{user?.email}</div>
                        </div>
                        <div className="info-group">
                            <label>Member Since</label>
                            <div className="info-value">
                                {new Date(user?.created_at).toLocaleDateString('en-US', {
                                    month: 'long',
                                    day: 'numeric',
                                    year: 'numeric'
                                })}
                            </div>
                        </div>
                    </div>

                    {/* Goals Card */}
                    <div className="card">
                        <div className="card-header-flex">
                            <h2>Fitness Goals</h2>
                            {!editing && (
                                <button onClick={() => setEditing(true)} className="btn btn-sm btn-primary">
                                    Edit Goals
                                </button>
                            )}
                        </div>

                        {!editing ? (
                            <div className="goals-display">
                                <div className="goal-item">
                                    <div className="goal-icon-large">👟</div>
                                    <div>
                                        <div className="goal-label">Daily Steps Goal</div>
                                        <div className="goal-value-large">{user?.daily_step_goal?.toLocaleString()}</div>
                                    </div>
                                </div>
                                <div className="goal-item">
                                    <div className="goal-icon-large">🔥</div>
                                    <div>
                                        <div className="goal-label">Daily Calories Goal</div>
                                        <div className="goal-value-large">{user?.daily_calorie_goal?.toLocaleString()}</div>
                                    </div>
                                </div>
                            </div>
                        ) : (
                            <form onSubmit={handleSubmit} className="goals-form">
                                <div className="form-group">
                                    <label htmlFor="daily_step_goal" className="form-label">
                                        Daily Steps Goal
                                    </label>
                                    <input
                                        type="number"
                                        id="daily_step_goal"
                                        name="daily_step_goal"
                                        className="form-input"
                                        value={formData.daily_step_goal}
                                        onChange={handleChange}
                                        min="1"
                                        disabled={loading}
                                    />
                                </div>

                                <div className="form-group">
                                    <label htmlFor="daily_calorie_goal" className="form-label">
                                        Daily Calories Goal
                                    </label>
                                    <input
                                        type="number"
                                        id="daily_calorie_goal"
                                        name="daily_calorie_goal"
                                        className="form-input"
                                        value={formData.daily_calorie_goal}
                                        onChange={handleChange}
                                        min="1"
                                        disabled={loading}
                                    />
                                </div>

                                <div className="form-actions">
                                    <button type="submit" className="btn btn-success" disabled={loading}>
                                        {loading ? 'Saving...' : 'Save Changes'}
                                    </button>
                                    <button type="button" onClick={handleCancel} className="btn btn-secondary" disabled={loading}>
                                        Cancel
                                    </button>
                                </div>
                            </form>
                        )}
                    </div>
                </div>

                {/* Info Section */}
                <div className="card info-card">
                    <h2>About Goal Optimization</h2>
                    <p>
                        Our smart goal optimization algorithm automatically adjusts your fitness goals based on your weekly performance:
                    </p>
                    <ul className="info-list">
                        <li>
                            <strong>Crushing it?</strong> If you achieve your goals ≥5 days per week, we'll increase them by 10% to keep challenging you.
                        </li>
                        <li>
                            <strong>Need support?</strong> If you achieve your goals ≤2 days per week, we'll decrease them by 5% to help you build consistency.
                        </li>
                        <li>
                            <strong>Steady progress?</strong> If you achieve your goals 3-4 days per week, we'll keep them the same.
                        </li>
                    </ul>
                    <p className="text-muted">
                        You can trigger goal optimization from the Dashboard or manually adjust your goals here anytime.
                    </p>
                </div>
            </div>
        </div>
    );
};

export default Profile;
