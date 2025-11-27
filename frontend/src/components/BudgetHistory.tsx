import React, { useEffect, useState } from 'react';
import axios from 'axios';
import './BudgetHistory.css';

interface BudgetEntry {
    id: number;
    date: string;
    amount: number;
    description: string;
}

const BudgetHistory: React.FC = () => {
    const [budgetEntries, setBudgetEntries] = useState<BudgetEntry[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const fetchBudgetHistory = async () => {
            try {
                const response = await axios.get('/api/budget-history');
                setBudgetEntries(response.data);
            } catch (err) {
                setError('Failed to fetch budget history');
            } finally {
                setLoading(false);
            }
        };

        fetchBudgetHistory();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>{error}</div>;
    }

    return (
        <div className="budget-history">
            <h2>Budget History</h2>
            <ul>
                {budgetEntries.map(entry => (
                    <li key={entry.id}>
                        <span>{entry.date}</span> - <span>${entry.amount.toFixed(2)}</span> - <span>{entry.description}</span>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default BudgetHistory;