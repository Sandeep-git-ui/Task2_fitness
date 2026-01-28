import './ProgressCard.css';

const ProgressCard = ({ title, value, unit, icon, color, subtitle }) => {
    return (
        <div className={`progress-card progress-card-${color}`}>
            <div className="progress-card-header">
                <span className="progress-card-title">{title}</span>
                <span className="progress-card-icon">{icon}</span>
            </div>
            <div className="progress-card-body">
                <div className="progress-card-value">
                    {value}
                    {unit && <span className="progress-card-unit">{unit}</span>}
                </div>
                {subtitle && <div className="progress-card-subtitle">{subtitle}</div>}
            </div>
        </div>
    );
};

export default ProgressCard;
