import React, { useEffect } from 'react';
import { Provider } from 'react-redux';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import store from './redux/store';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import ComplaintForm from './pages/ComplaintForm';
import ComplaintDetail from './pages/ComplaintDetail';
import Toaster from './components/Toast/Toaster';
import './styles/globals.css';

function App() {
  return (
    <Provider store={store}>
      <Router>
        <Layout>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/new-complaint" element={<ComplaintForm />} />
            <Route path="/complaint/:id" element={<ComplaintDetail />} />
          </Routes>
        </Layout>
        <Toaster />
      </Router>
    </Provider>
  );
}

export default App;
