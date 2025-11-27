import React, { useState, useEffect } from 'react';
import axios from 'axios';
import UserList from './UserList';
import './userSelection.css';

interface User {
    id: string;
    name: string;
}

const UserSelectionModal: React.FC = () => {
    const [users, setUsers] = useState<User[]>([]);
    const [loading, setLoading] = useState<boolean>(false);
    const [error, setError] = useState<string>('');
    const [isModalOpen, setIsModalOpen] = useState<boolean>(false);

    const openUserSelectionModal = () => {
        setLoading(true);
        setError('');
        axios.get('/api/v1/projects/users/')
            .then(response => {
                setUsers(response.data);
                setIsModalOpen(true);
            })
            .catch(() => {
                setError('Failed to load user list. Please try again.');
            })
            .finally(() => {
                setLoading(false);
            });
    };

    const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        const selectedUsers = getSelectedUsers();
        axios.post('/api/v1/projects/users/submit/', { users: selectedUsers })
            .then(() => {
                setIsModalOpen(false);
                alert('Users selected successfully.');
            })
            .catch(() => {
                setError('Failed to submit selected users. Please try again.');
            });
    };

    const getSelectedUsers = (): string[] => {
        const selectedUsers: string[] = [];
        const checkboxes = document.querySelectorAll<HTMLInputElement>('input[name="userCheckbox"]:checked');
        checkboxes.forEach(checkbox => {
            selectedUsers.push(checkbox.value);
        });
        return selectedUsers;
    };

    return (
        <div>
            <button id="userSelectionButton" onClick={openUserSelectionModal}>Select Users</button>
            {isModalOpen && (
                <div id="userSelectionModal" className="modal">
                    <div className="modal-content">
                        {loading && <div id="loadingIndicator">Loading...</div>}
                        {error && <div id="errorMessage">{error}</div>}
                        <form id="userForm" onSubmit={handleSubmit}>
                            <UserList users={users} />
                            <button type="submit">Submit</button>
                        </form>
                    </div>
                </div>
            )}
        </div>
    );
};

export default UserSelectionModal;