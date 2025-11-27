import React, { useState, useEffect } from 'react';
import PropTypes from 'prop-types';
import './TaskModal.css';

interface Task {
  title: string;
  estimatedHours: number;
}

interface TaskModalProps {
  taskData?: Task;
  onSubmit: (task: Task) => void;
  onCancel: () => void;
}

const TaskModal: React.FC<TaskModalProps> = ({ taskData, onSubmit, onCancel }) => {
  const [title, setTitle] = useState<string>(taskData?.title || '');
  const [estimatedHours, setEstimatedHours] = useState<number>(taskData?.estimatedHours || 0);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    if (taskData) {
      setTitle(taskData.title);
      setEstimatedHours(taskData.estimatedHours);
    }
  }, [taskData]);

  const handleSubmit = () => {
    if (!title || estimatedHours <= 0) {
      setError('Please fill in all required fields correctly.');
      return;
    }
    onSubmit({ title, estimatedHours });
  };

  return (
    <div className="task-modal">
      <h2>{taskData ? 'Edit Task' : 'Add Task'}</h2>
      {error && <div className="error">{error}</div>}
      <div>
        <label>
          Task Title:
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            required
          />
        </label>
      </div>
      <div>
        <label>
          Estimated Hours:
          <input
            type="number"
            value={estimatedHours}
            onChange={(e) => setEstimatedHours(Number(e.target.value))}
            required
          />
        </label>
      </div>
      <div className="modal-actions">
        <button onClick={handleSubmit}>{taskData ? 'Save Changes' : 'Add Task'}</button>
        <button onClick={onCancel}>Cancel</button>
      </div>
    </div>
  );
};

TaskModal.propTypes = {
  taskData: PropTypes.shape({
    title: PropTypes.string,
    estimatedHours: PropTypes.number,
  }),
  onSubmit: PropTypes.func.isRequired,
  onCancel: PropTypes.func.isRequired,
};

export default TaskModal;