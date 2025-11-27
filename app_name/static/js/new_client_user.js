const form = document.getElementById('clientUserForm');
const resultsSection = document.getElementById('results');

form.addEventListener('submit', async (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    try {
        const response = await fetch('/api/client_user', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data),
        });

        if (!response.ok) {
            const errorData = await response.json();
            resultsSection.innerHTML = `<p>Error: ${errorData.message}</p>`;
            return;
        }

        const resultData = await response.json();
        resultsSection.innerHTML = `<p>Success: ${resultData.message}</p>`;
    } catch (error) {
        resultsSection.innerHTML = `<p>Network error: ${error.message}</p>`;
    }
});