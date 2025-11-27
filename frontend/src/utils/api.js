import axios, { AxiosError } from 'axios';

const apiRequest = async (url: string, method: 'GET' | 'POST' | 'PUT' | 'DELETE', data?: any) => {
    try {
        const response = await axios({
            url,
            method,
            data,
        });
        return response.data;
    } catch (error) {
        const axiosError = error as AxiosError;
        console.error('API request error:', axiosError.message);
        return { error: axiosError.message };
    }
};

export default apiRequest;