import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import ClientCreationView from './components/ClientCreationView';
import KeyManagement from './components/KeyManagement';
import ChargeableHours from './components/ChargeableHours';
import BudgetManagement from './components/BudgetManagement';
import TaskScheduling from './components/TaskScheduling';
import ExpenseCreation from './components/ExpenseCreation';
import NotesManagement from './components/NotesManagement';
import TimeEntryManagement from './components/TimeEntryManagement';
import Modal from './components/Modal';
import './App.css';

const App: React.FC = () => {
  return (
    <Router>
      <div className="App">
        <Switch>
          <Route path="/clients" component={ClientCreationView} />
          <Route path="/keys" component={KeyManagement} />
          <Route path="/chargeable-hours" component={ChargeableHours} />
          <Route path="/budget/statistics" component={BudgetManagement} />
          <Route path="/tasks/schedule" component={TaskScheduling} />
          <Route path="/expenses/create" component={ExpenseCreation} />
          <Route path="/notes" component={NotesManagement} />
          <Route path="/time" component={TimeEntryManagement} />
        </Switch>
        <Modal />
      </div>
    </Router>
  );
};

export default App;