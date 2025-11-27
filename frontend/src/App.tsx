import React, { useState } from 'react';
import NewProjectModal from './components/NewProjectModal';
import ProjectStagesModal from './components/ProjectStagesModal';
import TaskArchiveModal from './components/TaskArchiveModal';
import BudgetManagement from './components/BudgetManagement';
import BudgetHistory from './components/BudgetHistory';
import './App.css';

const App: React.FC = () => {
    const [isNewProjectModalOpen, setNewProjectModalOpen] = useState(false);
    const [isProjectStagesModalOpen, setProjectStagesModalOpen] = useState(false);
    const [isTaskArchiveModalOpen, setTaskArchiveModalOpen] = useState(false);

    const openNewProjectModal = () => setNewProjectModalOpen(true);
    const closeNewProjectModal = () => setNewProjectModalOpen(false);

    const openProjectStagesModal = () => setProjectStagesModalOpen(true);
    const closeProjectStagesModal = () => setProjectStagesModalOpen(false);

    const openTaskArchiveModal = () => setTaskArchiveModalOpen(true);
    const closeTaskArchiveModal = () => setTaskArchiveModalOpen(false);

    return (
        <div>
            <BudgetManagement onOpenNewProject={openNewProjectModal} />
            <BudgetHistory />
            <NewProjectModal isOpen={isNewProjectModalOpen} onClose={closeNewProjectModal} />
            <ProjectStagesModal isOpen={isProjectStagesModalOpen} onClose={closeProjectStagesModal} />
            <TaskArchiveModal isOpen={isTaskArchiveModalOpen} onClose={closeTaskArchiveModal} />
        </div>
    );
};

export default App;