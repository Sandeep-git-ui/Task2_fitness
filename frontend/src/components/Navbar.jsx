import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './Navbar.css';

const Navbar = () => {
    const { user, logout } = useAuth();
    const location = useLocation();

    const isActive = (path) => {
        return location.pathname === path ? 'nav-link active' : 'nav-link';
    };

    return (
        <nav className="navbar">
            <div className="container navbar-container">
                <Link to="/" className="navbar-brand">
                    FitProgress 🚀
                </Link>

                <div className="navbar-menu">
                    {user ? (
                        <>
                            <Link to="/dashboard" className={isActive('/dashboard')}>
                                Dashboard
                            </Link>
                            <Link to="/workouts" className={isActive('/workouts')}>
                                Workouts
                            </Link>
                            <div className="navbar-user">
                                <Link to="/profile" className={isActive('/profile')}>
                                    <span className="user-avatar">👤</span>
                                    <span className="username">{user.username}</span>
                                </Link>
                                <button onClick={logout} className="btn-logout">
                                    Logout
                                </button>
                            </div>
                        </>
                    ) : (
                        <>
                            <Link to="/login" className={isActive('/login')}>
                                Login
                            </Link>
                            <Link to="/register" className={`btn btn-primary ${isActive('/register')}`}>
                                Register
                            </Link>
                        </>
                    )}
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
