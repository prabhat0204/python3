import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import InvoiceLineComponent from './components/InvoiceLineComponent';
import ClientCreationComponent from './components/ClientCreationComponent';
import NotesManagementComponent from './components/NotesManagementComponent';
import ProjectLeadershipComponent from './components/ProjectLeadershipComponent';
import './App.css';

const App: React.FC = () => {
  return (
    <Router>
      <Switch>
        <Route path="/invoice-lines" component={InvoiceLineComponent} />
        <Route path="/clients" component={ClientCreationComponent} />
        <Route path="/notes" component={NotesManagementComponent} />
        <Route path="/project-leadership" component={ProjectLeadershipComponent} />
      </Switch>
    </Router>
  );
};

export default App;