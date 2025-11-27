import axios from 'axios';

const submitForm = async (event: Event) => {
    event.preventDefault();
    const formData = new FormData(event.target as HTMLFormElement);
    
    try {
        const response = await axios.post('/api/submit', formData);
        alert('Form submitted successfully: ' + response.data.message);
    } catch (error) {
        alert('Error submitting form: ' + (error.response?.data?.message || error.message));
    }
};

const handleButtonClick = async () => {
    try {
        const response = await axios.get('/api/data');
        console.log('Data fetched successfully:', response.data);
    } catch (error) {
        alert('Error fetching data: ' + (error.response?.data?.message || error.message));
    }
};

document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('exampleForm') as HTMLFormElement;
    const button = document.getElementById('fetchDataButton') as HTMLButtonElement;

    if (form) {
        form.addEventListener('submit', submitForm);
    }

    if (button) {
        button.addEventListener('click', handleButtonClick);
    }
});