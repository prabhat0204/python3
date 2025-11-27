from django.urls import path
from .views import unauthorized_view, forbidden_view, ClientProfileView, ProjectSettingsView

urlpatterns = [
    path('401/', unauthorized_view, name='unauthorized'),
    path('config/', forbidden_view, name='forbidden'),
    path('client/<int:client_id>/edit/', ClientProfileView.as_view(), name='edit_client'),
    path('client/new/', ClientProfileView.as_view(), name='create_client'),
    path('project/settings/', ProjectSettingsView.as_view(), name='project_settings'),
]

import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import UnauthorizedPage from './UnauthorizedPage';
import ForbiddenPage from './ForbiddenPage';
import ClientProfile from './ClientProfile';
import ProjectSettings from './ProjectSettings';

const App: React.FC = () => {
    return (
        <Router>
            <Switch>
                <Route path="/401" component={UnauthorizedPage} />
                <Route path="/config" component={ForbiddenPage} />
                <Route path="/client/:clientId/edit" component={ClientProfile} />
                <Route path="/client/new" component={ClientProfile} />
                <Route path="/project/settings" component={ProjectSettings} />
            </Switch>
        </Router>
    );
};

export default App;

interface ClientProfileProps {
    clientId?: number; // Optional for new client creation
}

interface ProjectSettingsState {
    settings: any; // Define the structure of project settings
}