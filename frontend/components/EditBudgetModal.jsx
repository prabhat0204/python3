import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './EditBudgetModal.css';

interface EditBudgetModalProps {
    isOpen: boolean;
    budgetId: string;
    budgetName: string;
    budgetStatus: string;
    onClose: () => void;
}

const EditBudgetModal: React.FC<EditBudgetModalProps> = ({ isOpen, budgetId, budgetName, budgetStatus, onClose }) => {
    const [description, setDescription] = useState<string>('');

    useEffect(() => {
        if (isOpen) {
            setDescription('');
        }
    }, [isOpen]);

    const handleSubmit = async (event: React.FormEvent) => {
        event.preventDefault();
        try {
            await axios.put(`/api/budgets/${budgetId}/`, { description });
            onClose();
        } catch (error) {
            console.error('Error updating budget:', error);
        }
    };

    if (!isOpen) return null;

    return (
        <div className="modal">
            <div className="modal-content">
                <h2>Edit Budget</h2>
                <p>Name: {budgetName}</p>
                <p>Status: {budgetStatus}</p>
                <form onSubmit={handleSubmit}>
                    <textarea
                        value={description}
                        onChange={(e) => setDescription(e.target.value)}
                        placeholder="Change Request Description"
                        required
                    />
                    <div className="modal-buttons">
                        <button type="submit">Save Changes</button>
                        <button type="button" onClick={onClose}>Cancel</button>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default EditBudgetModal;