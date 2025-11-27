import axios from 'axios';

const API_URL = '/manage/create_new_project';

export interface ProjectData {
    name: string;
    description: string;
    startDate: string;
    endDate: string;
}

export const createProject = async (projectData: ProjectData): Promise<void> => {
    try {
        await axios.post(API_URL, projectData);
    } catch (error) {
        console.error('Error creating project:', error);
        throw error;
    }
};