import React, { useState } from 'react';
import axios from 'axios';
import './time_entry.css';

interface TimeEntryFormData {
    hours: number;
    description: string;
}

const TimeEntry: React.FC = () => {
    const [formData, setFormData] = useState<TimeEntryFormData>({ hours: 0, description: '' });
    const [loading, setLoading] = useState<boolean>(false);
    const [statusMessage, setStatusMessage] = useState<string>('');

    const handleChange = (event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        const { name, value } = event.target;
        setFormData({ ...formData, [name]: name === 'hours' ? Number(value) : value });
    };

    const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setLoading(true);
        setStatusMessage('');

        try {
            const response = await axios.post('/api/time', formData);
            setStatusMessage('Time entry submitted successfully!');
            setStatusMessage((prev) => ({ ...prev, color: 'green' }));
        } catch (error) {
            setStatusMessage('Error submitting time entry. Please try again.');
            setStatusMessage((prev) => ({ ...prev, color: 'red' }));
        } finally {
            setLoading(false);
        }
    };

    return (
        <form id="time-entry-form" onSubmit={handleSubmit}>
            <input
                type="number"
                name="hours"
                value={formData.hours}
                onChange={handleChange}
                placeholder="Hours"
                required
            />
            <textarea
                name="description"
                value={formData.description}
                onChange={handleChange}
                placeholder="Description"
                required
            />
            <button type="submit" disabled={loading}>
                {loading ? 'Submitting...' : 'Submit'}
            </button>
            <div id="loading-indicator" style={{ display: loading ? 'block' : 'none' }}>Loading...</div>
            <div id="status-message" style={{ color: statusMessage.color }}>{statusMessage}</div>
        </form>
    );
};

export default TimeEntry;