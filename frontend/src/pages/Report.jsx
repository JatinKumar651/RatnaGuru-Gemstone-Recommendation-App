import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { getFullReport } from '../services/api';
import { Loader2, ArrowLeft, BookOpen, Sun, Moon, Star } from 'lucide-react';
import ReactMarkdown from 'react-markdown';

const Report = () => {
  const navigate = useNavigate();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchReport = async () => {
      const storedData = localStorage.getItem('birthData');
      if (!storedData) {
        navigate('/birth-data');
        return;
      }

      try {
        const payload = JSON.parse(storedData);
        const result = await getFullReport(payload);
        setData(result);
      } catch (err) {
        console.error(err);
        setError('Failed to fetch the comprehensive report.');
      } finally {
        setLoading(false);
      }
    };

    fetchReport();
  }, [navigate]);

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center py-20">
        <Loader2 className="w-8 h-8 animate-spin text-accent mb-4" />
        <p className="text-secondary">RatnaGuru is generating your comprehensive report...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-20">
        <p className="text-red-500 mb-4">{error}</p>
        <button onClick={() => navigate('/birth-data')} className="text-primary hover:underline">
          Go back
        </button>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto pb-12">
      <div className="mb-6 flex items-center justify-between">
        <button onClick={() => navigate('/gemstones')} className="flex items-center text-sm text-secondary hover:text-primary">
          <ArrowLeft className="w-4 h-4 mr-1" /> Back to Gemstones
        </button>
      </div>

      <div className="bg-primary text-white p-8 rounded-2xl shadow-md mb-8">
        <div className="flex items-center space-x-3 mb-4">
          <BookOpen className="w-6 h-6 text-accent" />
          <h1 className="text-2xl font-bold">Vedic Astrology Report</h1>
        </div>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6">
          <div>
            <p className="text-xs text-gray-400 uppercase tracking-wider">Ascendant</p>
            <p className="font-semibold text-lg">{data?.birth_info?.ascendant}</p>
          </div>
          <div>
            <p className="text-xs text-gray-400 uppercase tracking-wider">Moon Sign</p>
            <p className="font-semibold text-lg flex items-center"><Moon className="w-4 h-4 mr-1 text-slate-300"/> {data?.birth_info?.moon_sign}</p>
          </div>
          <div>
            <p className="text-xs text-gray-400 uppercase tracking-wider">Sun Sign</p>
            <p className="font-semibold text-lg flex items-center"><Sun className="w-4 h-4 mr-1 text-amber-300"/> {data?.birth_info?.sun_sign}</p>
          </div>
          <div>
            <p className="text-xs text-gray-400 uppercase tracking-wider">Nakshatra</p>
            <p className="font-semibold text-lg">{data?.birth_info?.nakshatra}</p>
          </div>
        </div>
      </div>

      <div className="space-y-8">
        <div className="bg-surface p-6 rounded-2xl shadow-sm border border-gray-100">
          <h2 className="text-xl font-bold text-primary mb-6 flex items-center border-b border-gray-100 pb-4">
            <span className="bg-accent/10 text-accent p-2 rounded-lg mr-3">
              <Star className="w-5 h-5" />
            </span>
            AI Astrologer Guidance
          </h2>
          <div className="prose prose-sm md:prose-base prose-slate max-w-none text-secondary">
             <ReactMarkdown>{data?.ai_guidance}</ReactMarkdown>
          </div>
        </div>

        <div className="bg-surface p-6 rounded-2xl shadow-sm border border-gray-100">
          <h2 className="text-xl font-bold text-primary mb-4">Planetary Positions</h2>
          <div className="overflow-x-auto">
            <table className="w-full text-sm text-left">
              <thead className="text-xs text-gray-500 uppercase bg-gray-50">
                <tr>
                  <th className="px-4 py-3 rounded-tl-lg">Planet</th>
                  <th className="px-4 py-3">Sign</th>
                  <th className="px-4 py-3">House</th>
                  <th className="px-4 py-3 rounded-tr-lg">Dignity</th>
                </tr>
              </thead>
              <tbody>
                {data?.planets?.map((planet, i) => (
                  <tr key={i} className="border-b border-gray-50 last:border-0">
                    <td className="px-4 py-3 font-medium text-primary">
                      {planet.name} {planet.retrograde ? '(R)' : ''}
                    </td>
                    <td className="px-4 py-3 text-secondary">{planet.sign}</td>
                    <td className="px-4 py-3 text-secondary">{planet.house}</td>
                    <td className="px-4 py-3 text-secondary capitalize">{planet.dignity || 'Neutral'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Report;
