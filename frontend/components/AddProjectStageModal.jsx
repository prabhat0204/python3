import React, { useState } from 'react';
import axios from 'axios';
import './AddProjectStageModal.css';

interface AddProjectStageModalProps {
    isOpen: boolean;
    onClose: () => void;
}

const AddProjectStageModal: React.FC<AddProjectStageModalProps> = ({ isOpen, onClose }) => {
    const [stageName, setStageName] = useState<string>('');
    const [description, setDescription] = useState<string>('');

    const handleSave = async () => {
        try {
            await axios.post('/api/project_stages/', {
                stage_name: stageName,
                description: description,
            });
            onClose();
        } catch (error) {
            console.error('Error saving project stage:', error);
        }
    };

    if (!isOpen) return null;

    return (
        <div className="modal">
            <div className="modal-content">
                <h2>Add Project Stage</h2>
                <label>
                    Stage Name:
                    <input
                        type="text"
                        value={stageName}
                        onChange={(e) => setStageName(e.target.value)}
                    />
                </label>
                <label>
                    Description:
                    <textarea
                        value={description}
                        onChange={(e) => setDescription(e.target.value)}
                    />
                </label>
                <button onClick={handleSave}>Save</button>
                <button onClick={onClose}>Cancel</button>
            </div>
        </div>
    );
};

export default AddProjectStageModal;