// Summary: Basic React App component for dashboard MVP. Sets up routing for the dashboard and future pages (e.g., agents, tools). Integrates Redux if needed for state management. This provides the entry point for the frontend.

import React from 'react';
import { BrowserRouter as Router, Route, Routes } from 'react-router-dom';
import Dashboard from './components/Dashboard';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        {/* Add routes for agent management, tools, workflows, etc. */}
      </Routes>
    </Router>
  );
}

export default App;