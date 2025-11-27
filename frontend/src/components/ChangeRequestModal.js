import React, { useState } from 'react';
import axios from 'axios';
import './ChangeRequestModal.css';

interface ChangeRequestModalProps {
    isOpen: boolean;
    onClose: () => void;
    requestId: string;
}

const ChangeRequestModal: React.FC<ChangeRequestModalProps> = ({ isOpen, onClose, requestId }) => {
    const [notes, setNotes] = useState<string>('');
    const [status, setStatus] = useState<string>(''); // 'approved' or 'declined'
    const [error, setError] = useState<string>('');
    const [success, setSuccess] = useState<string>('');

    const handleNotesChange = (event: React.ChangeEvent<HTMLTextAreaElement>) => {
        setNotes(event.target.value);
    };

    const handleSubmit = async (event: React.FormEvent) => {
        event.preventDefault();
        if (!notes.trim()) {
            setError('Notes are required.');
            return;
        }
        setError('');
        try {
            const response = await axios.post(`/api/change-requests/${requestId}`, { status, notes });
            setSuccess('Change request processed successfully.');
            setNotes('');
            setStatus('');
        } catch (err) {
            setError('Failed to process change request.');
        }
    };

    if (!isOpen) return null;

    return (
        <div className="modal">
            <div className="modal-content">
                <span className="close" onClick={onClose}>&times;</span>
                <h2>Change Request</h2>
                <form onSubmit={handleSubmit}>
                    <textarea
                        value={notes}
                        onChange={handleNotesChange}
                        placeholder="Enter your notes here..."
                        required
                    />
                    <div>
                        <button type="button" onClick={() => setStatus('approved')}>Approve</button>
                        <button type="button" onClick={() => setStatus('declined')}>Decline</button>
                    </div>
                    <button type="submit">Submit</button>
                </form>
                {error && <div className="error">{error}</div>}
                {success && <div className="success">{success}</div>}
            </div>
        </div>
    );
};

export default ChangeRequestModal;