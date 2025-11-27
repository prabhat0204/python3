import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import PasswordReset from './components/PasswordReset';
import './App.css';

const App: React.FC = () => {
    return (
        <Router>
            <Switch>
                <Route path="/password-reset" component={PasswordReset} />
            </Switch>
        </Router>
    );
};

export default App;