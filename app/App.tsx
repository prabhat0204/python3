import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

interface TaskFormProps {
  onTaskAdded: (task: Task) => void;
}

interface Task {
  title: string;
  projectArea: string;
  priority: string;
  status: string;
  estimatedDuration: number;
}

const TaskForm: React.FC<TaskFormProps> = ({ onTaskAdded }) => {
  const [title, setTitle] = useState('');
  const [projectArea, setProjectArea] = useState('');
  const [priority, setPriority] = useState('');
  const [status, setStatus] = useState('');
  const [estimatedDuration, setEstimatedDuration] = useState<number | ''>('');
  const [errorMessage, setErrorMessage] = useState('');
  const [successMessage, setSuccessMessage] = useState('');

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    setErrorMessage('');
    setSuccessMessage('');

    try {
      const response = await axios.post('/task/add_task', {
        title,
        projectArea,
        priority,
        status,
        estimatedDuration,
      });

      onTaskAdded(response.data);
      setSuccessMessage('Task added successfully!');
      resetForm();
    } catch (error) {
      if (axios.isAxiosError(error) && error.response) {
        setErrorMessage(error.response.data.message);
      } else {
        setErrorMessage('An unexpected error occurred.');
      }
    }
  };

  const resetForm = () => {
    setTitle('');
    setProjectArea('');
    setPriority('');
    setStatus('');
    setEstimatedDuration('');
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label>Title:</label>
        <input type="text" value={title} onChange={(e) => setTitle(e.target.value)} required />
      </div>
      <div>
        <label>Project Area:</label>
        <input type="text" value={projectArea} onChange={(e) => setProjectArea(e.target.value)} required />
      </div>
      <div>
        <label>Priority:</label>
        <select value={priority} onChange={(e) => setPriority(e.target.value)} required>
          <option value="">Select</option>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>
      <div>
        <label>Status:</label>
        <select value={status} onChange={(e) => setStatus(e.target.value)} required>
          <option value="">Select</option>
          <option value="not_started">Not Started</option>
          <option value="in_progress">In Progress</option>
          <option value="completed">Completed</option>
        </select>
      </div>
      <div>
        <label>Estimated Duration (hours):</label>
        <input type="number" value={estimatedDuration} onChange={(e) => setEstimatedDuration(e.target.value)} required />
      </div>
      <button type="submit">Add Task</button>
      {errorMessage && <div className="error">{errorMessage}</div>}
      {successMessage && <div className="success">{successMessage}</div>}
    </form>
  );
};

const App: React.FC = () => {
  const [tasks, setTasks] = useState<Task[]>([]);

  const handleTaskAdded = (task: Task) => {
    setTasks((prevTasks) => [...prevTasks, task]);
  };

  return (
    <div>
      <h1>Task Manager</h1>
      <TaskForm onTaskAdded={handleTaskAdded} />
      <ul>
        {tasks.map((task, index) => (
          <li key={index}>
            {task.title} - {task.projectArea} - {task.priority} - {task.status} - {task.estimatedDuration} hours
          </li>
        ))}
      </ul>
    </div>
  );
};

export default App;