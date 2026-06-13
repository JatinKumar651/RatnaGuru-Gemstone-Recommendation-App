import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Sparkles, FileText, MessageCircle, Info } from 'lucide-react';

const Navbar = () => {
  const location = useLocation();

  const isActive = (path) => location.pathname === path;

  const NavItem = ({ to, icon: Icon, children }) => (
    <Link
      to={to}
      className={`flex items-center space-x-2 px-3 py-2 rounded-md transition-colors ${
        isActive(to)
          ? 'bg-primary text-white'
          : 'text-secondary hover:bg-gray-100 hover:text-primary'
      }`}
    >
      <Icon className="w-4 h-4" />
      <span className="font-medium text-sm">{children}</span>
    </Link>
  );

  return (
    <nav className="border-b border-gray-200 bg-surface">
      <div className="container mx-auto px-4 h-16 flex items-center justify-between">
        <Link to="/" className="flex items-center space-x-2">
          <Sparkles className="w-6 h-6 text-accent" />
          <span className="text-xl font-bold tracking-tight text-primary">RatnaGuru</span>
        </Link>
        <div className="hidden md:flex space-x-1">
          <NavItem to="/birth-data" icon={Info}>Birth Details</NavItem>
          <NavItem to="/gemstones" icon={Sparkles}>Gemstones</NavItem>
          <NavItem to="/report" icon={FileText}>Full Report</NavItem>
          <NavItem to="/chat" icon={MessageCircle}>Ask Guru</NavItem>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
