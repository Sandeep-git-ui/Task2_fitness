/**
 * Steps Chart Component using Recharts
 */
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

const StepsChart = ({ data }) => {
    // Transform data for Recharts
    const chartData = data.dates?.map((date, index) => ({
        date: new Date(date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }),
        steps: data.steps[index],
    })) || [];

    return (
        <div className="chart-container">
            <h3 className="chart-title">Steps Trend</h3>
            <ResponsiveContainer width="100%" height={300}>
                <LineChart data={chartData}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#475569" />
                    <XAxis
                        dataKey="date"
                        stroke="#94a3b8"
                        style={{ fontSize: '0.75rem' }}
                    />
                    <YAxis
                        stroke="#94a3b8"
                        style={{ fontSize: '0.75rem' }}
                    />
                    <Tooltip
                        contentStyle={{
                            backgroundColor: '#1e293b',
                            border: '1px solid #475569',
                            borderRadius: '0.5rem',
                            color: '#f1f5f9'
                        }}
                    />
                    <Legend />
                    <Line
                        type="monotone"
                        dataKey="steps"
                        stroke="#6366f1"
                        strokeWidth={2}
                        dot={{ fill: '#6366f1', r: 4 }}
                        activeDot={{ r: 6 }}
                    />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
};

export default StepsChart;
