import React, { useState } from 'react';
import axios from 'axios';
import './ProjectStageModal.css';

interface ProjectStageModalProps {
    isOpen: boolean;
    onClose: () => void;
    onStageAdded: () => void;
}

const ProjectStageModal: React.FC<ProjectStageModalProps> = ({ isOpen, onClose, onStageAdded }) => {
    const [stageName, setStageName] = useState<string>('');
    const [error, setError] = useState<string>('');
    const [success, setSuccess] = useState<string>('');

    const handleSubmit = async (event: React.FormEvent) => {
        event.preventDefault();
        setError('');
        setSuccess('');

        if (!stageName) {
            setError('Stage name is required');
            return;
        }

        try {
            const response = await axios.post('/api/project-stages', { name: stageName });
            if (response.status === 201) {
                setSuccess('Project stage added successfully');
                onStageAdded();
                setStageName('');
            }
        } catch (error) {
            setError('Failed to add project stage. Please try again.');
        }
    };

    if (!isOpen) return null;

    return (
        <div className="modal-overlay">
            <div className="modal-content">
                <h2>Add Project Stage</h2>
                <form onSubmit={handleSubmit}>
                    <div>
                        <label htmlFor="stageName">Stage Name</label>
                        <input
                            type="text"
                            id="stageName"
                            value={stageName}
                            onChange={(e) => setStageName(e.target.value)}
                        />
                    </div>
                    {error && <div className="error-message">{error}</div>}
                    {success && <div className="success-message">{success}</div>}
                    <button type="submit">Add Stage</button>
                    <button type="button" onClick={onClose}>Cancel</button>
                </form>
            </div>
        </div>
    );
};

export default ProjectStageModal;