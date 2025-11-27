import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './EditBudgetModal.scss';

interface EditBudgetModalProps {
    isOpen: boolean;
    budgetId: string;
    onClose: () => void;
}

const EditBudgetModal: React.FC<EditBudgetModalProps> = ({ isOpen, budgetId, onClose }) => {
    const [budgetDetails, setBudgetDetails] = useState<{ amount: number; description: string } | null>(null);
    const [notification, setNotification] = useState<string>('');
    const [loading, setLoading] = useState<boolean>(false);

    useEffect(() => {
        if (isOpen) {
            fetchBudgetDetails();
        }
    }, [isOpen, budgetId]);

    const fetchBudgetDetails = async () => {
        try {
            const response = await axios.get(`/api/budgets/${budgetId}`);
            setBudgetDetails(response.data);
        } catch (error) {
            setNotification('Error fetching budget details.');
        }
    };

    const handleSave = async () => {
        if (budgetDetails) {
            setLoading(true);
            try {
                await axios.put(`/api/budgets/${budgetId}`, budgetDetails);
                setNotification('Budget updated successfully.');
                onClose();
            } catch (error) {
                setNotification('Error updating budget.');
            } finally {
                setLoading(false);
            }
        }
    };

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        if (budgetDetails) {
            setBudgetDetails({ ...budgetDetails, [name]: value });
        }
    };

    return (
        isOpen && (
            <div className="modal">
                <div className="modal-content">
                    <h2>Edit Budget</h2>
                    {notification && <div className="notification">{notification}</div>}
                    {budgetDetails && (
                        <div>
                            <label>
                                Amount:
                                <input
                                    type="number"
                                    name="amount"
                                    value={budgetDetails.amount}
                                    onChange={handleChange}
                                />
                            </label>
                            <label>
                                Description:
                                <input
                                    type="text"
                                    name="description"
                                    value={budgetDetails.description}
                                    onChange={handleChange}
                                />
                            </label>
                            <button onClick={handleSave} disabled={loading}>
                                {loading ? 'Saving...' : 'Save'}
                            </button>
                            <button onClick={onClose}>Cancel</button>
                        </div>
                    )}
                </div>
            </div>
        )
    );
};

export default EditBudgetModal;