import React, { useState } from 'react';
import { Modal, Button, TextArea } from 'your-component-library'; // Replace with actual component library imports
import './BudgetChangeRequestModal.css';

interface BudgetChangeRequestModalProps {
    isOpen: boolean;
    onClose: () => void;
    requestDetails: string;
    onSubmit: (notes: string) => Promise<void>;
}

const BudgetChangeRequestModal: React.FC<BudgetChangeRequestModalProps> = ({ isOpen, onClose, requestDetails, onSubmit }) => {
    const [notes, setNotes] = useState<string>('');
    const [error, setError] = useState<string | null>(null);
    const [success, setSuccess] = useState<boolean>(false);

    const handleApprove = async () => {
        try {
            await onSubmit(notes);
            setSuccess(true);
            setError(null);
        } catch (err) {
            setError('Failed to process the request. Please try again.');
            setSuccess(false);
        }
    };

    return (
        <Modal isOpen={isOpen} onClose={onClose}>
            <h2>Budget Change Request</h2>
            <p>{requestDetails}</p>
            <TextArea 
                value={notes} 
                onChange={(e) => setNotes(e.target.value)} 
                placeholder="Add your notes here..." 
            />
            {error && <div className="error-message">{error}</div>}
            {success && <div className="success-message">Request processed successfully!</div>}
            <div className="modal-actions">
                <Button onClick={handleApprove}>Approve</Button>
                <Button onClick={onClose}>Decline</Button>
            </div>
        </Modal>
    );
};

export default BudgetChangeRequestModal;