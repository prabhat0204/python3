import React, { useEffect, useState } from 'react';
import axios from 'axios';
import './ProjectSettings.scss';

interface ProjectSettingsProps {
    projectId: string;
}

interface ProjectDetails {
    name: string;
    description: string;
    jobRate: number;
    purchaseOrderNumber: string;
}

const ProjectSettings: React.FC<ProjectSettingsProps> = ({ projectId }) => {
    const [projectDetails, setProjectDetails] = useState<ProjectDetails | null>(null);
    const [errorMessage, setErrorMessage] = useState<string>('');
    const [isLoading, setIsLoading] = useState<boolean>(true);

    useEffect(() => {
        const fetchProjectDetails = async () => {
            try {
                const response = await axios.get(`/api/projects/${projectId}`);
                setProjectDetails(response.data);
            } catch (error) {
                setErrorMessage('Failed to fetch project details.');
            } finally {
                setIsLoading(false);
            }
        };

        fetchProjectDetails();
    }, [projectId]);

    const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        if (!projectDetails) return;

        try {
            const response = await axios.post(`/api/projects/${projectId}`, projectDetails);
            if (response.status === 200) {
                alert('Project settings updated successfully.');
            }
        } catch (error) {
            setErrorMessage('Failed to update project settings.');
        }
    };

    const handleChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        if (projectDetails) {
            setProjectDetails({
                ...projectDetails,
                [event.target.name]: event.target.value,
            });
        }
    };

    const handleJobRateChange = () => {
        // Logic to open modal for changing job rate
    };

    const handlePurchaseOrderChange = () => {
        // Logic to open modal for changing purchase order number
    };

    if (isLoading) {
        return <div>Loading...</div>;
    }

    return (
        <div className="project-settings">
            <h2>Project Settings</h2>
            {errorMessage && <div className="error-message">{errorMessage}</div>}
            {projectDetails && (
                <form onSubmit={handleSubmit}>
                    <div>
                        <label>Name:</label>
                        <input
                            type="text"
                            name="name"
                            value={projectDetails.name}
                            onChange={handleChange}
                        />
                    </div>
                    <div>
                        <label>Description:</label>
                        <input
                            type="text"
                            name="description"
                            value={projectDetails.description}
                            onChange={handleChange}
                        />
                    </div>
                    <div>
                        <label>Job Rate:</label>
                        <input
                            type="number"
                            name="jobRate"
                            value={projectDetails.jobRate}
                            onChange={handleChange}
                        />
                        <button type="button" onClick={handleJobRateChange}>Change Job Rate</button>
                    </div>
                    <div>
                        <label>Purchase Order Number:</label>
                        <input
                            type="text"
                            name="purchaseOrderNumber"
                            value={projectDetails.purchaseOrderNumber}
                            onChange={handleChange}
                        />
                        <button type="button" onClick={handlePurchaseOrderChange}>Change Purchase Order</button>
                    </div>
                    <button type="submit">Save Settings</button>
                </form>
            )}
        </div>
    );
};

export default ProjectSettings;