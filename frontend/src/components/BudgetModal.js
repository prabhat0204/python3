import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './BudgetModal.css';

interface BudgetModalProps {
  budgetData?: {
    value: number;
    notes?: string;
  };
  onSubmit: (data: { value: number; notes?: string }) => void;
}

const BudgetModal: React.FC<BudgetModalProps> = ({ budgetData, onSubmit }) => {
  const [budgetValue, setBudgetValue] = useState<number>(budgetData?.value || 0);
  const [budgetNotes, setBudgetNotes] = useState<string>(budgetData?.notes || '');
  const [submissionStatus, setSubmissionStatus] = useState<'idle' | 'loading' | 'success' | 'error'>('idle');

  useEffect(() => {
    if (budgetData) {
      setBudgetValue(budgetData.value);
      setBudgetNotes(budgetData.notes || '');
    }
  }, [budgetData]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmissionStatus('loading');
    try {
      const response = budgetData
        ? await axios.put(`/api/budgets/${budgetData.value}`, { value: budgetValue, notes: budgetNotes })
        : await axios.post('/api/budgets', { value: budgetValue, notes: budgetNotes });
      onSubmit(response.data);
      setSubmissionStatus('success');
    } catch (error) {
      setSubmissionStatus('error');
    }
  };

  const handleCancel = () => {
    onSubmit(null);
  };

  const isValidNumber = (value: number) => !isNaN(value) && value > 0;

  return (
    <div className="budget-modal">
      <form onSubmit={handleSubmit}>
        <div>
          <label htmlFor="budgetValue">Budget Value</label>
          <input
            type="number"
            id="budgetValue"
            value={budgetValue}
            onChange={(e) => setBudgetValue(Number(e.target.value))}
            required
          />
        </div>
        <div>
          <label htmlFor="budgetNotes">Budget Notes</label>
          <textarea
            id="budgetNotes"
            value={budgetNotes}
            onChange={(e) => setBudgetNotes(e.target.value)}
          />
        </div>
        <button type="submit" disabled={!isValidNumber(budgetValue) || submissionStatus === 'loading'}>
          {budgetData ? 'Edit Budget' : 'Create Budget'}
        </button>
        <button type="button" onClick={handleCancel}>
          Cancel
        </button>
      </form>
      {submissionStatus === 'success' && <div className="notification success">Budget saved successfully!</div>}
      {submissionStatus === 'error' && <div className="notification error">Failed to save budget. Please try again.</div>}
    </div>
  );
};

export default BudgetModal;