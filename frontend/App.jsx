import React, { useState } from 'react';
import Modal from './components/Modal';
import Notification from './components/Notification';
import './App.css';

const App: React.FC = () => {
    const [isModalVisible, setModalVisible] = useState<boolean>(false);
    const [notification, setNotification] = useState<string | null>(null);

    const handleOpenModal = () => {
        setModalVisible(true);
    };

    const handleCloseModal = () => {
        setModalVisible(false);
    };

    const handleUserAction = () => {
        setNotification('User action completed successfully!');
        setTimeout(() => setNotification(null), 3000);
        handleCloseModal();
    };

    return (
        <div className="app">
            <h1>My Application</h1>
            <button onClick={handleOpenModal}>Open Modal</button>
            {isModalVisible && (
                <Modal onClose={handleCloseModal} onUserAction={handleUserAction} />
            )}
            {notification && <Notification message={notification} />}
        </div>
    );
};

export default App;