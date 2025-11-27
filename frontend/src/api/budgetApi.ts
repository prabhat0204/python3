import axios, { AxiosResponse } from 'axios';

interface ProjectStage {
    id: number;
    name: string;
    status: string;
}

interface ApiResponse<T> {
    data: T;
    message: string;
}

const API_BASE_URL = '/api/budget';

export const fetchProjectStages = async (): Promise<ProjectStage[]> => {
    try {
        const response: AxiosResponse<ApiResponse<ProjectStage[]>> = await axios.get(`${API_BASE_URL}/stages`);
        return response.data.data;
    } catch (error) {
        handleError(error);
        throw new Error('Failed to fetch project stages');
    }
};

export const updateStage = async (stageId: number, updatedData: Partial<ProjectStage>): Promise<ProjectStage> => {
    try {
        const response: AxiosResponse<ApiResponse<ProjectStage>> = await axios.put(`${API_BASE_URL}/stages/${stageId}`, updatedData);
        return response.data.data;
    } catch (error) {
        handleError(error);
        throw new Error('Failed to update project stage');
    }
};

export const archiveTask = async (taskId: number): Promise<void> => {
    try {
        await axios.delete(`${API_BASE_URL}/tasks/${taskId}`);
    } catch (error) {
        handleError(error);
        throw new Error('Failed to archive task');
    }
};

const handleError = (error: any): void => {
    if (axios.isAxiosError(error)) {
        console.error('API Error:', error.response?.data.message || error.message);
    } else {
        console.error('Unexpected Error:', error);
    }
};