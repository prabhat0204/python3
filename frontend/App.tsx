import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Route, Switch, Redirect } from 'react-router-dom';
import LoginForm from './components/LoginForm';
import ProjectStatusReport from './components/ProjectStatusReport';
import BudgetManagement from './components/BudgetManagement';
import { AuthProvider } from './context/AuthContext';
import './styles/App.scss';

const App: React.FC = () => {
  const [isAuthenticated, setIsAuthenticated] = useState<boolean>(false);

  useEffect(() => {
    // Logic to check user authentication status
    const checkAuth = async () => {
      // Simulate an API call to check authentication
      const response = await fetch('/api/auth/check');
      if (response.ok) {
        setIsAuthenticated(true);
      }
    };
    checkAuth();
  }, []);

  return (
    <AuthProvider value={{ isAuthenticated, setIsAuthenticated }}>
      <Router>
        <Switch>
          <Route path="/login" component={LoginForm} />
          <Route path="/project-status" render={() => (
            isAuthenticated ? <ProjectStatusReport /> : <Redirect to="/login" />
          )} />
          <Route path="/budget" render={() => (
            isAuthenticated ? <BudgetManagement /> : <Redirect to="/login" />
          )} />
          <Redirect from="/" to="/login" />
        </Switch>
      </Router>
    </AuthProvider>
  );
};

export default App;