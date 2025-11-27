import React, { useState } from 'react';
import { useHistory } from 'react-router-dom';
import './BudgetChangeRequestModal.css';

interface ChangeRequest {
    id: number;
    details: string;
    notes: string;
}

interface BudgetChangeRequestModalProps {
    changeRequest: ChangeRequest;
    onClose: () => void;
}

const BudgetChangeRequestModal: React.FC<BudgetChangeRequestModalProps> = ({ changeRequest, onClose }) => {
    const history = useHistory();
    const [loading, setLoading] = useState(false);

    const handleApprove = async () => {
        setLoading(true);
        try {
            await fetch('/api/budget_change_requests/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ id: changeRequest.id, status: 'approved' }),
            });
            history.push('/success');
        } catch (error) {
            console.error('Error approving change request:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleDecline = async () => {
        setLoading(true);
        try {
            await fetch('/api/budget_change_requests/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ id: changeRequest.id, status: 'declined' }),
            });
            history.push('/success');
        } catch (error) {
            console.error('Error declining change request:', error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="modal">
            <div className="modal-content">
                <h2>Change Request Details</h2>
                <p>{changeRequest.details}</p>
                <p>Notes: {changeRequest.notes}</p>
                <button onClick={handleApprove} disabled={loading}>
                    {loading ? 'Approving...' : 'Approve'}
                </button>
                <button onClick={handleDecline} disabled={loading}>
                    {loading ? 'Declining...' : 'Decline'}
                </button>
                <button onClick={onClose}>Close</button>
            </div>
        </div>
    );
};

export default BudgetChangeRequestModal;