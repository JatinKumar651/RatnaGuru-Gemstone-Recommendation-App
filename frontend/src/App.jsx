import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import BirthDataForm from './pages/BirthDataForm';
import Recommendations from './pages/Recommendations';
import Report from './pages/Report';
import Chat from './pages/Chat';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-background flex flex-col">
        <Navbar />
        <main className="flex-grow container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/birth-data" element={<BirthDataForm />} />
            <Route path="/gemstones" element={<Recommendations />} />
            <Route path="/report" element={<Report />} />
            <Route path="/chat" element={<Chat />} />
          </Routes>
        </main>
        <footer className="py-6 text-center text-sm text-secondary border-t border-gray-200">
          <p>© {new Date().getFullYear()} RatnaGuru \u2014 Vedic Gemstone Guidance</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
