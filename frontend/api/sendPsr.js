import axios from 'axios';

interface SendPsrParams {
    project_id: string;
    start_date: string;
    end_date: string;
}

export const sendPsr = async ({ project_id, start_date, end_date }: SendPsrParams): Promise<string> => {
    try {
        const response = await axios.post('/api/send_psr', {
            project_id,
            start_date,
            end_date,
        });

        if (response.status === 200) {
            return 'PSR sent successfully!';
        } else {
            return 'Failed to send PSR. Please try again.';
        }
    } catch (error) {
        if (axios.isAxiosError(error) && error.response) {
            return `Error: ${error.response.data.message}`;
        }
        return 'An unexpected error occurred. Please try again.';
    }
};