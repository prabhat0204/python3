import React, { useState } from 'react';
import './project_area_view.css';

interface ModalProps {
    isOpen: boolean;
    onClose: () => void;
    onSubmit: (notes: string) => Promise<void>;
}

const Modal: React.FC<ModalProps> = ({ isOpen, onClose, onSubmit }) => {
    const [notes, setNotes] = useState<string>('');
    const [responseMessage, setResponseMessage] = useState<string>('');
    
    const handleSubmit = async () => {
        try {
            await onSubmit(notes);
            setResponseMessage('Notes submitted successfully!');
            setNotes('');
        } catch (error) {
            setResponseMessage('Error submitting notes: ' + (error as Error).message);
        }
    };

    if (!isOpen) return null;

    return (
        <div className="modal">
            <div className="modal-content">
                <span className="close" onClick={onClose}>&times;</span>
                <textarea
                    value={notes}
                    onChange={(e) => setNotes(e.target.value)}
                    placeholder="Enter deferral notes"
                />
                <button onClick={handleSubmit}>Submit Notes</button>
                {responseMessage && <p style={{ color: responseMessage.includes('Error') ? 'red' : 'green' }}>{responseMessage}</p>}
            </div>
        </div>
    );
};

const ProjectAreaView: React.FC = () => {
    const [isModalOpen, setModalOpen] = useState<boolean>(false);

    const handleOpenModal = () => {
        setModalOpen(true);
    };

    const handleCloseModal = () => {
        setModalOpen(false);
    };

    const handleSubmitNotes = async (notes: string) => {
        const response = await fetch('/api/deferral-notes', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ notes }),
        });

        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
    };

    return (
        <div>
            <button id="openModal" onClick={handleOpenModal}>Open Modal</button>
            <Modal isOpen={isModalOpen} onClose={handleCloseModal} onSubmit={handleSubmitNotes} />
        </div>
    );
};

export default ProjectAreaView;