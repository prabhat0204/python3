import React, { useState } from 'react';
import './SendPsrModal.css';

interface SendPsrModalProps {
    projectId: string;
    onClose: () => void;
}

const SendPsrModal: React.FC<SendPsrModalProps> = ({ projectId, onClose }) => {
    const [startDate, setStartDate] = useState<string>('');
    const [endDate, setEndDate] = useState<string>('');
    const [validationMessage, setValidationMessage] = useState<string>('');
    const [successMessage, setSuccessMessage] = useState<string>('');
    const [errorMessage, setErrorMessage] = useState<string>('');

    const handleSubmit = async (event: React.FormEvent) => {
        event.preventDefault();
        setValidationMessage('');
        setSuccessMessage('');
        setErrorMessage('');

        if (!startDate || !endDate) {
            setValidationMessage('Both start date and end date are required.');
            return;
        }

        if (new Date(startDate) > new Date(endDate)) {
            setValidationMessage('Start date must be before end date.');
            return;
        }

        try {
            const response = await fetch('/api/send_psr', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ projectId, startDate, endDate }),
            });

            if (!response.ok) {
                throw new Error('Failed to send PSR');
            }

            setSuccessMessage('PSR sent successfully!');
        } catch (error) {
            setErrorMessage(error.message);
        }
    };

    return (
        <div className="modal">
            <div className="modal-content">
                <h2>Send PSR</h2>
                <p>Please select the date range for the report. Total job hours will be included.</p>
                <form onSubmit={handleSubmit}>
                    <div>
                        <label htmlFor="startDate">Start Date:</label>
                        <input
                            type="date"
                            id="startDate"
                            value={startDate}
                            onChange={(e) => setStartDate(e.target.value)}
                        />
                    </div>
                    <div>
                        <label htmlFor="endDate">End Date:</label>
                        <input
                            type="date"
                            id="endDate"
                            value={endDate}
                            onChange={(e) => setEndDate(e.target.value)}
                        />
                    </div>
                    {validationMessage && <div className="validation-message">{validationMessage}</div>}
                    {successMessage && <div className="success-message">{successMessage}</div>}
                    {errorMessage && <div className="error-message">{errorMessage}</div>}
                    <button type="submit">Send PSR</button>
                    <button type="button" onClick={onClose}>Close</button>
                </form>
            </div>
        </div>
    );
};

export default SendPsrModal;