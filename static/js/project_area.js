import axios from 'axios';

const projectAreaContainer = document.getElementById('project-area-container');

async function fetchProjectArea(id) {
    try {
        const response = await axios.get(`/api/project/area/${id}`);
        updateUI(response.data);
    } catch (error) {
        handleError(error);
    }
}

function updateUI(data) {
    if (!data || data.length === 0) {
        projectAreaContainer.innerHTML = '<p>No project areas found.</p>';
        return;
    }

    const projectAreasHtml = data.map(area => `
        <div class="project-area">
            <h3>${area.name}</h3>
            <p>${area.description}</p>
        </div>
    `).join('');

    projectAreaContainer.innerHTML = projectAreasHtml;
}

function handleError(error) {
    console.error('Error fetching project area:', error);
    projectAreaContainer.innerHTML = '<p>There was an error fetching the project areas. Please try again later.</p>';
}

export { fetchProjectArea };