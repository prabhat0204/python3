import React, { useEffect, useState } from 'react';
import './dashboard.css';

interface Job {
    id: number;
    title: string;
    company: string;
    location: string;
    description: string;
}

const Dashboard: React.FC = () => {
    const [jobs, setJobs] = useState<Job[]>([]);
    const [error, setError] = useState<string>('');
    const [filter, setFilter] = useState<string>('');
    const [sortOrder, setSortOrder] = useState<string>('asc');

    useEffect(() => {
        const fetchJobs = async () => {
            try {
                const response = await fetch('https://api.example.com/jobs');
                if (!response.ok) {
                    throw new Error('Network response was not ok');
                }
                const data = await response.json();
                setJobs(data);
            } catch (error) {
                setError('Failed to fetch job data');
            }
        };
        fetchJobs();
    }, []);

    const handleFilterChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        setFilter(event.target.value);
    };

    const handleSortChange = (event: React.ChangeEvent<HTMLSelectElement>) => {
        setSortOrder(event.target.value);
    };

    const filteredJobs = jobs.filter(job => job.title.toLowerCase().includes(filter.toLowerCase()));
    const sortedJobs = filteredJobs.sort((a, b) => {
        if (sortOrder === 'asc') {
            return a.title.localeCompare(b.title);
        } else {
            return b.title.localeCompare(a.title);
        }
    });

    return (
        <div className="dashboard">
            <h1>Job Dashboard</h1>
            {error && <div className="error-message">{error}</div>}
            <input type="text" placeholder="Filter by title" value={filter} onChange={handleFilterChange} />
            <select value={sortOrder} onChange={handleSortChange}>
                <option value="asc">Sort Ascending</option>
                <option value="desc">Sort Descending</option>
            </select>
            <ul>
                {sortedJobs.map(job => (
                    <li key={job.id}>
                        <h2>{job.title}</h2>
                        <p>{job.company} - {job.location}</p>
                        <p>{job.description}</p>
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default Dashboard;