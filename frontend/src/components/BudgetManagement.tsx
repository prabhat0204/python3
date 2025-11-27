import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './BudgetManagement.css';

interface BudgetFormData {
    id?: number;
    name: string;
    amount: number;
}

const BudgetManagement: React.FC = () => {
    const [isModalOpen, setIsModalOpen] = useState<boolean>(false);
    const [formData, setFormData] = useState<BudgetFormData>({ name: '', amount: 0 });
    const [budgets, setBudgets] = useState<BudgetFormData[]>([]);
    const [notification, setNotification] = useState<string>('');

    useEffect(() => {
        fetchBudgets();
    }, []);

    const fetchBudgets = async () => {
        try {
            const response = await axios.get('/api/budgets');
            setBudgets(response.data);
        } catch (error) {
            setNotification('Error fetching budgets');
        }
    };

    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData({ ...formData, [name]: name === 'amount' ? Number(value) : value });
    };

    const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            if (formData.id) {
                await axios.put(`/api/budgets/${formData.id}`, formData);
                setNotification('Budget updated successfully');
            } else {
                await axios.post('/api/budgets', formData);
                setNotification('Budget created successfully');
            }
            fetchBudgets();
            setIsModalOpen(false);
            setFormData({ name: '', amount: 0 });
        } catch (error) {
            setNotification('Error saving budget');
        }
    };

    const openModal = (budget?: BudgetFormData) => {
        if (budget) {
            setFormData(budget);
        } else {
            setFormData({ name: '', amount: 0 });
        }
        setIsModalOpen(true);
    };

    const closeModal = () => {
        setIsModalOpen(false);
        setFormData({ name: '', amount: 0 });
    };

    return (
        <div className="budget-management">
            <h1>Budget Management</h1>
            <button onClick={() => openModal()}>Add Budget</button>
            {notification && <div className="notification">{notification}</div>}
            <ul>
                {budgets.map(budget => (
                    <li key={budget.id}>
                        {budget.name} - ${budget.amount}
                        <button onClick={() => openModal(budget)}>Edit</button>
                    </li>
                ))}
            </ul>
            {isModalOpen && (
                <div className="modal">
                    <form onSubmit={handleSubmit}>
                        <label>
                            Name:
                            <input type="text" name="name" value={formData.name} onChange={handleInputChange} required />
                        </label>
                        <label>
                            Amount:
                            <input type="number" name="amount" value={formData.amount} onChange={handleInputChange} required />
                        </label>
                        <button type="submit">Save</button>
                        <button type="button" onClick={closeModal}>Cancel</button>
                    </form>
                </div>
            )}
        </div>
    );
};

export default BudgetManagement;