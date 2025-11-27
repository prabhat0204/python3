import React, { useState } from 'react';
import axios from 'axios';
import './new_client_view.css';

interface FormData {
    name: string;
    email: string;
    // Add other fields as necessary
}

const NewClientView: React.FC = () => {
    const [formData, setFormData] = useState<FormData>({ name: '', email: '' });
    const [resultMessage, setResultMessage] = useState<string>('');

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData({ ...formData, [name]: value });
    };

    const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        try {
            const response = await axios.post('/api/new_client_view', formData);
            setResultMessage(`Success: ${response.data.message}`);
        } catch (error) {
            if (axios.isAxiosError(error) && error.response) {
                setResultMessage(`Error: ${error.response.data.message}`);
            } else {
                setResultMessage('Error: An unexpected error occurred.');
            }
        }
    };

    return (
        <div>
            <form id="new-client-form" onSubmit={handleSubmit}>
                <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    placeholder="Name"
                    required
                />
                <input
                    type="email"
                    name="email"
                    value={formData.email}
                    onChange={handleChange}
                    placeholder="Email"
                    required
                />
                <button type="submit">Submit</button>
            </form>
            <div id="results">
                <p>{resultMessage}</p>
            </div>
        </div>
    );
};

export default NewClientView;