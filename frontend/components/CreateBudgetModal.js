import React, { useState } from 'react';
import './CreateBudgetModal.css';

interface CreateBudgetModalProps {
    isOpen: boolean;
    onClose: () => void;
}

const CreateBudgetModal: React.FC<CreateBudgetModalProps> = ({ isOpen, onClose }) => {
    const [budgetName, setBudgetName] = useState<string>('');
    const [startDate, setStartDate] = useState<string>('');
    const [endDate, setEndDate] = useState<string>('');
    const [error, setError] = useState<string>('');
    const [successMessage, setSuccessMessage] = useState<string>('');

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setSuccessMessage('');

        if (!budgetName || !startDate || !endDate) {
            setError('All fields are required.');
            return;
        }

        try {
            const response = await fetch('/api/budgets', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ budgetName, startDate, endDate }),
            });

            if (!response.ok) {
                throw new Error('Failed to create budget');
            }

            setSuccessMessage('Budget created successfully!');
            setBudgetName('');
            setStartDate('');
            setEndDate('');
        } catch (error) {
            setError(error.message);
        }
    };

    if (!isOpen) return null;

    return (
        <div className="modal">
            <div className="modal-content">
                <span className="close" onClick={onClose}>&times;</span>
                <h2>Create Budget</h2>
                {error && <div className="error">{error}</div>}
                {successMessage && <div className="success">{successMessage}</div>}
                <form onSubmit={handleSubmit}>
                    <div>
                        <label htmlFor="budgetName">Budget Name:</label>
                        <input
                            type="text"
                            id="budgetName"
                            value={budgetName}
                            onChange={(e) => setBudgetName(e.target.value)}
                        />
                    </div>
                    <div>
                        <label htmlFor="startDate">Start Date:</label>
                        <input
                            type="date"
                            id="startDate"
                            value={startDate}
                            onChange={(e) => setStartDate(e.target.value)}
                        />
                    </div>
                    <div>
                        <label htmlFor="endDate">End Date:</label>
                        <input
                            type="date"
                            id="endDate"
                            value={endDate}
                            onChange={(e) => setEndDate(e.target.value)}
                        />
                    </div>
                    <button type="submit">Create Budget</button>
                </form>
            </div>
        </div>
    );
};

export default CreateBudgetModal;