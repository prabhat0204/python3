import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

export const fetchProjectData = async (projectId: string): Promise<any> => {
    try {
        const response = await axios.get(`${API_BASE_URL}/projects/${projectId}`);
        return response.data;
    } catch (error) {
        throw new Error(`Error fetching project data: ${error.message}`);
    }
};

export const updateProjectBudget = async (projectId: string, budget: number): Promise<any> => {
    try {
        const response = await axios.put(`${API_BASE_URL}/projects/${projectId}/budget`, { budget });
        return response.data;
    } catch (error) {
        throw new Error(`Error updating project budget: ${error.message}`);
    }
};