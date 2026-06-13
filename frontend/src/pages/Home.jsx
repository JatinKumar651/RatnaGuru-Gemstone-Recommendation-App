import React from 'react';
import { Link } from 'react-router-dom';
import Gemstone3D from '../components/Gemstone3D';
import { ArrowRight, Star } from 'lucide-react';

const Home = () => {
  return (
    <div className="max-w-4xl mx-auto py-12">
      <div className="text-center space-y-6 mb-12">
        <h1 className="text-4xl md:text-5xl font-bold tracking-tight text-primary">
          Discover Your <span className="text-accent">Vedic Gemstone</span>
        </h1>
        <p className="text-lg text-secondary max-w-2xl mx-auto leading-relaxed">
          Unlock personalized astrological insights. Enter your birth details to reveal the gemstones that align with your unique planetary energies, fostering balance and prosperity.
        </p>
        
        <div className="flex justify-center pt-4">
          <Link
            to="/birth-data"
            className="inline-flex items-center space-x-2 bg-primary text-white px-6 py-3 rounded-md font-medium hover:bg-slate-800 transition-colors"
          >
            <span>Begin Your Journey</span>
            <ArrowRight className="w-4 h-4" />
          </Link>
        </div>
      </div>

      <div className="mb-16">
        <Gemstone3D />
      </div>

      <div className="grid md:grid-cols-3 gap-8 text-center">
        <div className="p-6 bg-surface rounded-xl border border-gray-100 shadow-sm">
          <div className="w-12 h-12 bg-slate-50 text-accent rounded-full flex items-center justify-center mx-auto mb-4">
            <Star className="w-6 h-6" />
          </div>
          <h3 className="font-semibold text-lg mb-2">Vedic Accuracy</h3>
          <p className="text-sm text-secondary">Based on ancient Jyotish principles, analyzing your ascendant and planetary dignities.</p>
        </div>
        <div className="p-6 bg-surface rounded-xl border border-gray-100 shadow-sm">
          <div className="w-12 h-12 bg-slate-50 text-accent rounded-full flex items-center justify-center mx-auto mb-4">
            <Star className="w-6 h-6" />
          </div>
          <h3 className="font-semibold text-lg mb-2">Personalized</h3>
          <p className="text-sm text-secondary">Recommendations tailored specifically to your exact time and location of birth.</p>
        </div>
        <div className="p-6 bg-surface rounded-xl border border-gray-100 shadow-sm">
          <div className="w-12 h-12 bg-slate-50 text-accent rounded-full flex items-center justify-center mx-auto mb-4">
            <Star className="w-6 h-6" />
          </div>
          <h3 className="font-semibold text-lg mb-2">AI Guidance</h3>
          <p className="text-sm text-secondary">Chat with our AI Astrologer RatnaGuru to dive deeper into your chart's meaning.</p>
        </div>
      </div>
    </div>
  );
};

export default Home;
