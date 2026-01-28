/**
 * Workouts Page - Log and view workouts
 */
import { useState, useEffect } from 'react';
import api from '../api/axios';
import './Workouts.css';

const Workouts = () => {
    const [workouts, setWorkouts] = useState([]);
    const [loading, setLoading] = useState(true);
    const [showForm, setShowForm] = useState(false);
    const [formData, setFormData] = useState({
        date: new Date().toISOString().split('T')[0],
        workout_type: 'Running',
        duration_minutes: '',
        calories_burned: '',
        step_count: '',
    });
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');

    useEffect(() => {
        fetchWorkouts();
    }, []);

    const fetchWorkouts = async () => {
        try {
            setLoading(true);
            const response = await api.get('/api/workouts?page=1&page_size=20');
            setWorkouts(response.data.workouts || []);
        } catch (error) {
            console.error('Error fetching workouts:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value,
        });
        setError('');
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setSuccess('');

        // Validation
        if (!formData.date || !formData.workout_type || !formData.duration_minutes ||
            !formData.calories_burned || !formData.step_count) {
            setError('Please fill in all fields');
            return;
        }

        if (formData.duration_minutes <= 0 || formData.calories_burned < 0 || formData.step_count < 0) {
            setError('Please enter valid positive numbers');
            return;
        }

        try {
            await api.post('/api/workouts', {
                date: formData.date,
                workout_type: formData.workout_type,
                duration_minutes: parseInt(formData.duration_minutes),
                calories_burned: parseInt(formData.calories_burned),
                step_count: parseInt(formData.step_count),
            });

            setSuccess('Workout logged successfully!');
            setShowForm(false);
            setFormData({
                date: new Date().toISOString().split('T')[0],
                workout_type: 'Running',
                duration_minutes: '',
                calories_burned: '',
                step_count: '',
            });

            // Refresh workouts list
            fetchWorkouts();
        } catch (error) {
            setError(error.response?.data?.detail || 'Failed to log workout');
        }
    };

    const handleDelete = async (workoutId) => {
        if (!confirm('Are you sure you want to delete this workout?')) {
            return;
        }

        try {
            await api.delete(`/api/workouts/${workoutId}`);
            setSuccess('Workout deleted successfully!');
            fetchWorkouts();
        } catch (error) {
            setError('Failed to delete workout');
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
        <div className="workouts-page">
            <div className="container">
                <div className="page-header">
                    <div>
                        <h1>Workout Log 💪</h1>
                        <p className="text-muted">Track your fitness activities</p>
                    </div>
                    <button
                        onClick={() => setShowForm(!showForm)}
                        className="btn btn-primary"
                    >
                        {showForm ? 'Cancel' : '+ Add Workout'}
                    </button>
                </div>

                {error && <div className="alert alert-error">{error}</div>}
                {success && <div className="alert alert-success">{success}</div>}

                {showForm && (
                    <div className="card workout-form-card">
                        <h2>Log New Workout</h2>
                        <form onSubmit={handleSubmit} className="workout-form">
                            <div className="form-row">
                                <div className="form-group">
                                    <label htmlFor="date" className="form-label">Date</label>
                                    <input
                                        type="date"
                                        id="date"
                                        name="date"
                                        className="form-input"
                                        value={formData.date}
                                        onChange={handleChange}
                                        max={new Date().toISOString().split('T')[0]}
                                    />
                                </div>

                                <div className="form-group">
                                    <label htmlFor="workout_type" className="form-label">Workout Type</label>
                                    <select
                                        id="workout_type"
                                        name="workout_type"
                                        className="form-select"
                                        value={formData.workout_type}
                                        onChange={handleChange}
                                    >
                                        <option value="Running">Running</option>
                                        <option value="Cycling">Cycling</option>
                                        <option value="Gym">Gym</option>
                                        <option value="Walking">Walking</option>
                                        <option value="Swimming">Swimming</option>
                                        <option value="Yoga">Yoga</option>
                                        <option value="HIIT">HIIT</option>
                                        <option value="Other">Other</option>
                                    </select>
                                </div>
                            </div>

                            <div className="form-row">
                                <div className="form-group">
                                    <label htmlFor="duration_minutes" className="form-label">Duration (minutes)</label>
                                    <input
                                        type="number"
                                        id="duration_minutes"
                                        name="duration_minutes"
                                        className="form-input"
                                        placeholder="30"
                                        value={formData.duration_minutes}
                                        onChange={handleChange}
                                        min="1"
                                    />
                                </div>

                                <div className="form-group">
                                    <label htmlFor="calories_burned" className="form-label">Calories Burned</label>
                                    <input
                                        type="number"
                                        id="calories_burned"
                                        name="calories_burned"
                                        className="form-input"
                                        placeholder="300"
                                        value={formData.calories_burned}
                                        onChange={handleChange}
                                        min="0"
                                    />
                                </div>

                                <div className="form-group">
                                    <label htmlFor="step_count" className="form-label">Steps</label>
                                    <input
                                        type="number"
                                        id="step_count"
                                        name="step_count"
                                        className="form-input"
                                        placeholder="5000"
                                        value={formData.step_count}
                                        onChange={handleChange}
                                        min="0"
                                    />
                                </div>
                            </div>

                            <button type="submit" className="btn btn-success btn-lg">
                                Log Workout
                            </button>
                        </form>
                    </div>
                )}

                <div className="workouts-list">
                    <h2>Recent Workouts</h2>
                    {workouts.length === 0 ? (
                        <div className="empty-state">
                            <p>No workouts logged yet. Start tracking your fitness journey!</p>
                        </div>
                    ) : (
                        <div className="workouts-grid">
                            {workouts.map((workout) => (
                                <div key={workout.id} className="workout-card">
                                    <div className="workout-header">
                                        <div className="workout-type">{workout.workout_type}</div>
                                        <div className="workout-date">
                                            {new Date(workout.date).toLocaleDateString('en-US', {
                                                month: 'short',
                                                day: 'numeric',
                                                year: 'numeric'
                                            })}
                                        </div>
                                    </div>
                                    <div className="workout-stats">
                                        <div className="workout-stat">
                                            <span className="stat-icon">⏱️</span>
                                            <span className="stat-value">{workout.duration_minutes} min</span>
                                        </div>
                                        <div className="workout-stat">
                                            <span className="stat-icon">🔥</span>
                                            <span className="stat-value">{workout.calories_burned} cal</span>
                                        </div>
                                        <div className="workout-stat">
                                            <span className="stat-icon">👟</span>
                                            <span className="stat-value">{workout.step_count.toLocaleString()} steps</span>
                                        </div>
                                    </div>
                                    <button
                                        onClick={() => handleDelete(workout.id)}
                                        className="btn btn-sm btn-danger workout-delete"
                                    >
                                        Delete
                                    </button>
                                </div>
                            ))}
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Workouts;
