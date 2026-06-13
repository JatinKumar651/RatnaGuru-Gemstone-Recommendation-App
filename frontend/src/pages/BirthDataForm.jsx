import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { submitBirthData } from '../services/api';
import { Loader2 } from 'lucide-react';

const BirthDataForm = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  
  const [formData, setFormData] = useState({
    name: '',
    year: 2000,
    month: 1,
    day: 1,
    hour: 12,
    minute: 0,
    city: '',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: ['year', 'month', 'day', 'hour', 'minute'].includes(name) 
        ? parseInt(value) || 0 
        : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      // Send birth data to backend
      const result = await submitBirthData(formData);
      
      // Store in local storage to use in other pages
      localStorage.setItem('birthData', JSON.stringify(formData));
      localStorage.setItem('birthAnalysis', JSON.stringify(result));
      
      navigate('/gemstones');
    } catch (err) {
      console.error(err);
      setError('Failed to analyze birth data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-xl mx-auto">
      <div className="bg-surface p-8 rounded-2xl shadow-sm border border-gray-100">
        <h2 className="text-2xl font-bold text-primary mb-2">Birth Details</h2>
        <p className="text-secondary mb-6 text-sm">
          Enter your precise birth information for accurate astrological calculations.
        </p>

        {error && (
          <div className="bg-red-50 text-red-600 p-3 rounded-md mb-6 text-sm">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-sm font-medium text-secondary mb-1">Name</label>
            <input
              type="text"
              name="name"
              required
              value={formData.name}
              onChange={handleChange}
              className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white transition-colors"
              placeholder="Your full name"
            />
          </div>

          <div className="grid grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-secondary mb-1">Day</label>
              <input type="number" name="day" min="1" max="31" required value={formData.day} onChange={handleChange} className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white" />
            </div>
            <div>
              <label className="block text-sm font-medium text-secondary mb-1">Month</label>
              <input type="number" name="month" min="1" max="12" required value={formData.month} onChange={handleChange} className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white" />
            </div>
            <div>
              <label className="block text-sm font-medium text-secondary mb-1">Year</label>
              <input type="number" name="year" min="1900" max="2100" required value={formData.year} onChange={handleChange} className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white" />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-secondary mb-1">Hour (0-23)</label>
              <input type="number" name="hour" min="0" max="23" required value={formData.hour} onChange={handleChange} className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white" />
            </div>
            <div>
              <label className="block text-sm font-medium text-secondary mb-1">Minute (0-59)</label>
              <input type="number" name="minute" min="0" max="59" required value={formData.minute} onChange={handleChange} className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white" />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-secondary mb-1">City of Birth</label>
            <input
              type="text"
              name="city"
              required
              value={formData.city}
              onChange={handleChange}
              className="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-md focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white transition-colors"
              placeholder="e.g. New Delhi"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 px-4 bg-primary text-white rounded-md font-medium hover:bg-slate-800 transition-colors flex items-center justify-center space-x-2 disabled:opacity-70 mt-6"
          >
            {loading && <Loader2 className="w-4 h-4 animate-spin" />}
            <span>{loading ? 'Analyzing Chart...' : 'Calculate Chart'}</span>
          </button>
        </form>
      </div>
    </div>
  );
};

export default BirthDataForm;
