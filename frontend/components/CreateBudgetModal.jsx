import React, { useState } from 'react';
import axios from 'axios';
import './CreateBudgetModal.css';

interface CreateBudgetModalProps {
    onClose: () => void;
    onSuccess: () => void;
}

const CreateBudgetModal: React.FC<CreateBudgetModalProps> = ({ onClose, onSuccess }) => {
    const [budgetName, setBudgetName] = useState<string>('');
    const [startDate, setStartDate] = useState<string>('');
    const [endDate, setEndDate] = useState<string>('');
    const [error, setError] = useState<string | null>(null);
    const [success, setSuccess] = useState<boolean>(false);

    const handleSubmit = async (event: React.FormEvent) => {
        event.preventDefault();
        setError(null);
        setSuccess(false);

        try {
            await axios.post('/api/budgets/', {
                budgetName,
                startDate,
                endDate,
            });
            setSuccess(true);
            onSuccess();
        } catch (err) {
            setError('Failed to create budget. Please try again.');
        }
    };

    return (
        <div className="modal">
            <form onSubmit={handleSubmit}>
                <h2>Create Budget</h2>
                <div>
                    <label htmlFor="budgetName">Budget Name</label>
                    <input
                        type="text"
                        id="budgetName"
                        value={budgetName}
                        onChange={(e) => setBudgetName(e.target.value)}
                        required
                    />
                </div>
                <div>
                    <label htmlFor="startDate">Start Date</label>
                    <input
                        type="date"
                        id="startDate"
                        value={startDate}
                        onChange={(e) => setStartDate(e.target.value)}
                        required
                    />
                </div>
                <div>
                    <label htmlFor="endDate">End Date</label>
                    <input
                        type="date"
                        id="endDate"
                        value={endDate}
                        onChange={(e) => setEndDate(e.target.value)}
                        required
                    />
                </div>
                {error && <p className="error">{error}</p>}
                {success && <p className="success">Budget created successfully!</p>}
                <button type="submit">Create Budget</button>
                <button type="button" onClick={onClose}>Cancel</button>
            </form>
        </div>
    );
};

export default CreateBudgetModal;