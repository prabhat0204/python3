import { useState } from 'react';
import React from 'react';
import ReactDOM from 'react-dom';
import './client_profile.css';

const ClientProfile = () => {
    const [users, setUsers] = useState([]);
    const [newUser, setNewUser] = useState({ name: '', email: '' });
    const [error, setError] = useState('');

    const fetchUsers = async () => {
        try {
            const response = await fetch('/api/users');
            const data = await response.json();
            setUsers(data);
        } catch (err) {
            setError('Failed to fetch users');
        }
    };

    const handleInputChange = (e) => {
        const { name, value } = e.target;
        setNewUser({ ...newUser, [name]: value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const response = await fetch('/api/users', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(newUser),
            });
            if (!response.ok) {
                throw new Error('Failed to create user');
            }
            const createdUser = await response.json();
            setUsers([...users, createdUser]);
            setNewUser({ name: '', email: '' });
        } catch (err) {
            setError(err.message);
        }
    };

    React.useEffect(() => {
        fetchUsers();
    }, []);

    return (
        <div className="client-profile">
            <h1>Client Profile</h1>
            {error && <div className="error-message">{error}</div>}
            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    name="name"
                    value={newUser.name}
                    onChange={handleInputChange}
                    placeholder="User Name"
                    required
                />
                <input
                    type="email"
                    name="email"
                    value={newUser.email}
                    onChange={handleInputChange}
                    placeholder="User Email"
                    required
                />
                <button type="submit">Add User</button>
            </form>
            <ul>
                {users.map((user) => (
                    <li key={user.id}>{user.name} - {user.email}</li>
                ))}
            </ul>
        </div>
    );
};

ReactDOM.render(<ClientProfile />, document.getElementById('root'));