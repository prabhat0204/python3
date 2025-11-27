import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { createProjectBudget, fetchProjectDetails } from '../../redux/actions/projectActions';
import './EditProjectBudget.css';

interface ProjectBudgetProps {
    projectId: string;
}

const EditProjectBudget: React.FC<ProjectBudgetProps> = ({ projectId }) => {
    const dispatch = useDispatch();
    const projectDetails = useSelector((state: any) => state.project.projectDetails);
    const [budgetNotes, setBudgetNotes] = useState<string>('');
    const [budgetValue, setBudgetValue] = useState<number>(0);
    const [successMessage, setSuccessMessage] = useState<string>('');
    const [errorMessage, setErrorMessage] = useState<string>('');

    useEffect(() => {
        const fetchDetails = async () => {
            try {
                await dispatch(fetchProjectDetails(projectId));
            } catch (error) {
                setErrorMessage('Failed to fetch project details.');
            }
        };
        fetchDetails();
    }, [dispatch, projectId]);

    const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            await dispatch(createProjectBudget({ projectId, budgetNotes, budgetValue }));
            setSuccessMessage('Budget updated successfully!');
            setErrorMessage('');
        } catch (error) {
            setErrorMessage('Failed to update budget.');
            setSuccessMessage('');
        }
    };

    return (
        <div className="edit-project-budget">
            <h2>Edit Project Budget</h2>
            {successMessage && <div className="success-message">{successMessage}</div>}
            {errorMessage && <div className="error-message">{errorMessage}</div>}
            <form onSubmit={handleSubmit}>
                <div>
                    <label htmlFor="budgetNotes">Budget Notes:</label>
                    <textarea
                        id="budgetNotes"
                        value={budgetNotes}
                        onChange={(e) => setBudgetNotes(e.target.value)}
                    />
                </div>
                <div>
                    <label htmlFor="budgetValue">Budget Value:</label>
                    <input
                        type="number"
                        id="budgetValue"
                        value={budgetValue}
                        onChange={(e) => setBudgetValue(Number(e.target.value))}
                    />
                </div>
                <button type="submit">Update Budget</button>
            </form>
        </div>
    );
};

export default EditProjectBudget;