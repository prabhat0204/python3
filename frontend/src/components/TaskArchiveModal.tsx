import React, { useState, useEffect } from 'react';
import { useHistory } from 'react-router-dom';
import axios from 'axios';
import './TaskArchiveModal.scss';

interface TaskArchiveModalProps {
    isOpen: boolean;
    onClose: () => void;
    taskId: string;
}

const TaskArchiveModal: React.FC<TaskArchiveModalProps> = ({ isOpen, onClose, taskId }) => {
    const [isLoading, setIsLoading] = useState(false);
    const [errorMessage, setErrorMessage] = useState<string | null>(null);
    const history = useHistory();

    const handleArchive = async () => {
        setIsLoading(true);
        setErrorMessage(null);
        try {
            const response = await axios.post(`/api/tasks/${taskId}/archive`);
            if (response.status === 200) {
                onClose();
                history.push('/tasks');
            }
        } catch (error) {
            if (axios.isAxiosError(error) && error.response) {
                setErrorMessage(error.response.data.message);
            } else {
                setErrorMessage('An unexpected error occurred.');
            }
        } finally {
            setIsLoading(false);
        }
    };

    useEffect(() => {
        if (!isOpen) {
            setErrorMessage(null);
        }
    }, [isOpen]);

    if (!isOpen) return null;

    return (
        <div className="task-archive-modal">
            <div className="modal-content">
                <h2>Confirm Archive</h2>
                <p>Are you sure you want to archive this task?</p>
                {errorMessage && <p className="error-message">{errorMessage}</p>}
                <div className="modal-actions">
                    <button onClick={onClose} disabled={isLoading}>Cancel</button>
                    <button onClick={handleArchive} disabled={isLoading}>
                        {isLoading ? 'Archiving...' : 'Confirm Archive'}
                    </button>
                </div>
            </div>
        </div>
    );
};

export default TaskArchiveModal;