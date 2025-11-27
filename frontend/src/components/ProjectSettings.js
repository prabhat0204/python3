import React, { useState, useEffect } from 'react';
import axios from 'axios';
import ProjectHeader from './ProjectHeader';
import BudgetTracker from './BudgetTracker';
import ProjectArea from './ProjectArea';
import AddTaskModal from './AddTaskModal';
import AddAreaModal from './AddAreaModal';
import Notification from './Notification';
import './ProjectSettings.css';

interface Task {
    id: number;
    name: string;
    status: string;
}

interface ProjectArea {
    id: number;
    name: string;
    tasks: Task[];
}

interface ProjectSettings {
    jobNumber: string;
    clientName: string;
    budget: number;
    projectAreas: ProjectArea[];
}

const ProjectSettings: React.FC = () => {
    const [projectSettings, setProjectSettings] = useState<ProjectSettings | null>(null);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);
    const [showAddTaskModal, setShowAddTaskModal] = useState<boolean>(false);
    const [showAddAreaModal, setShowAddAreaModal] = useState<boolean>(false);
    const [notification, setNotification] = useState<string | null>(null);

    useEffect(() => {
        const fetchProjectSettings = async () => {
            try {
                const response = await axios.get('/api/project-settings');
                setProjectSettings(response.data);
            } catch (err) {
                setError('Failed to load project settings');
            } finally {
                setLoading(false);
            }
        };
        fetchProjectSettings();
    }, []);

    const handleAddTask = (task: Task) => {
        // Logic to add task
        setNotification('Task added successfully');
        setShowAddTaskModal(false);
    };

    const handleAddArea = (area: ProjectArea) => {
        // Logic to add project area
        setNotification('Project area added successfully');
        setShowAddAreaModal(false);
    };

    if (loading) return <div>Loading...</div>;
    if (error) return <div>{error}</div>;

    return (
        <div className="project-settings">
            {notification && <Notification message={notification} />}
            <ProjectHeader jobNumber={projectSettings.jobNumber} clientName={projectSettings.clientName} />
            <BudgetTracker budget={projectSettings.budget} />
            <button onClick={() => setShowAddAreaModal(true)}>Add Project Area</button>
            {projectSettings.projectAreas.map(area => (
                <ProjectArea key={area.id} area={area} onAddTask={() => setShowAddTaskModal(true)} />
            ))}
            {showAddTaskModal && <AddTaskModal onAddTask={handleAddTask} onClose={() => setShowAddTaskModal(false)} />}
            {showAddAreaModal && <AddAreaModal onAddArea={handleAddArea} onClose={() => setShowAddAreaModal(false)} />}
        </div>
    );
};

export default ProjectSettings;