import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { getGemstones } from '../services/api';
import { Loader2, ArrowLeft, Star, Heart } from 'lucide-react';

const Recommendations = () => {
  const navigate = useNavigate();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchRecommendations = async () => {
      const storedData = localStorage.getItem('birthData');
      if (!storedData) {
        navigate('/birth-data');
        return;
      }

      try {
        const payload = JSON.parse(storedData);
        const result = await getGemstones(payload);
        setData(result);
      } catch (err) {
        console.error(err);
        setError('Failed to fetch recommendations.');
      } finally {
        setLoading(false);
      }
    };

    fetchRecommendations();
  }, [navigate]);

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center py-20">
        <Loader2 className="w-8 h-8 animate-spin text-accent mb-4" />
        <p className="text-secondary">Analyzing your planetary positions...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-20">
        <p className="text-red-500 mb-4">{error}</p>
        <button onClick={() => navigate('/birth-data')} className="text-primary hover:underline">
          Go back and try again
        </button>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto">
      <div className="mb-8 flex items-center justify-between">
        <button onClick={() => navigate('/birth-data')} className="flex items-center text-sm text-secondary hover:text-primary">
          <ArrowLeft className="w-4 h-4 mr-1" /> Back
        </button>
        <div className="text-right">
          <p className="text-sm text-secondary">Ascendant</p>
          <p className="font-semibold text-primary">{data?.ascendant} ({data?.ascendant_lord})</p>
        </div>
      </div>

      <div className="bg-surface p-6 rounded-2xl shadow-sm border border-gray-100 mb-8">
        <h2 className="text-2xl font-bold text-primary mb-2">Your Vedic Gemstones</h2>
        <p className="text-secondary whitespace-pre-line text-sm leading-relaxed">
          {data?.summary}
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        {data?.recommendations?.map((rec, index) => (
          <div key={index} className="bg-surface rounded-xl border border-gray-100 p-6 shadow-sm hover:shadow-md transition-shadow relative overflow-hidden">
            <div className={`absolute top-0 right-0 w-2 h-full ${rec.priority === 'primary' ? 'bg-accent' : rec.priority === 'secondary' ? 'bg-slate-400' : 'bg-rose-400'}`}></div>
            
            <div className="flex justify-between items-start mb-4">
              <div>
                <span className="text-xs font-semibold uppercase tracking-wider text-secondary mb-1 block">
                  {rec.priority} Gemstone
                </span>
                <h3 className="text-xl font-bold text-primary">{rec.gemstone}</h3>
                <p className="text-sm text-accent">for {rec.associated_planet}</p>
              </div>
              {rec.priority === 'primary' && <Star className="w-6 h-6 text-accent" />}
              {rec.priority === 'remedial' && <Heart className="w-6 h-6 text-rose-400" />}
            </div>

            <p className="text-sm text-secondary mb-4 leading-relaxed">{rec.reason}</p>

            <div className="grid grid-cols-2 gap-y-3 gap-x-4 text-sm mt-4 pt-4 border-t border-gray-100">
              <div>
                <span className="block text-xs text-gray-400">Finger</span>
                <span className="font-medium text-primary">{rec.finger}</span>
              </div>
              <div>
                <span className="block text-xs text-gray-400">Metal</span>
                <span className="font-medium text-primary">{rec.metal}</span>
              </div>
              <div>
                <span className="block text-xs text-gray-400">Day to Wear</span>
                <span className="font-medium text-primary">{rec.day_to_wear}</span>
              </div>
              <div>
                <span className="block text-xs text-gray-400">Weight</span>
                <span className="font-medium text-primary">{rec.weight_carat}</span>
              </div>
              <div className="col-span-2">
                <span className="block text-xs text-gray-400">Substitute</span>
                <span className="font-medium text-primary">{rec.semi_gemstone}</span>
              </div>
              <div className="col-span-2 bg-slate-50 p-3 rounded-md mt-2">
                <span className="block text-xs text-gray-500 mb-1">Activation Mantra</span>
                <span className="font-medium text-accent italic">{rec.mantra}</span>
              </div>
            </div>
          </div>
        ))}
      </div>
      
      {(!data?.recommendations || data.recommendations.length === 0) && (
        <div className="text-center py-12 bg-surface rounded-xl border border-gray-100">
          <p className="text-secondary">No specific gemstones recommended for this chart configuration.</p>
        </div>
      )}
    </div>
  );
};

export default Recommendations;
