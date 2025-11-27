import React, { useState } from 'react';
import './AddProjectStageModal.css';

interface AddProjectStageModalProps {
    isOpen: boolean;
    onClose: () => void;
    onSave: (stageName: string, description: string) => Promise<void>;
}

const AddProjectStageModal: React.FC<AddProjectStageModalProps> = ({ isOpen, onClose, onSave }) => {
    const [stageName, setStageName] = useState<string>('');
    const [description, setDescription] = useState<string>('');
    const [error, setError] = useState<string>('');
    const [success, setSuccess] = useState<string>('');

    const handleSave = async () => {
        if (!stageName || !description) {
            setError('All fields are required.');
            return;
        }
        setError('');
        try {
            await onSave(stageName, description);
            setSuccess('Stage added successfully!');
            setStageName('');
            setDescription('');
        } catch (err) {
            setError('Failed to add stage. Please try again.');
        }
    };

    return (
        isOpen ? (
            <div className="modal-overlay">
                <div className="modal-content">
                    <h2>Add Project Stage</h2>
                    {error && <div className="error-message">{error}</div>}
                    {success && <div className="success-message">{success}</div>}
                    <input
                        type="text"
                        placeholder="Stage Name"
                        value={stageName}
                        onChange={(e) => setStageName(e.target.value)}
                    />
                    <textarea
                        placeholder="Description"
                        value={description}
                        onChange={(e) => setDescription(e.target.value)}
                    />
                    <div className="modal-buttons">
                        <button onClick={handleSave}>Save</button>
                        <button onClick={onClose}>Cancel</button>
                    </div>
                </div>
            </div>
        ) : null
    );
};

export default AddProjectStageModal;