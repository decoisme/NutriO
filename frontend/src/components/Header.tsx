import React from 'react';
import { ViewType } from '../types';

interface HeaderProps {
  currentView: ViewType;
  onNavigate: (view: ViewType) => void;
  mealCount: number;
}

const Header: React.FC<HeaderProps> = ({ currentView, onNavigate, mealCount }) => {
  return (
    <header className="bg-gradient-to-r from-primary-600 to-primary-700 text-white shadow-lg">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="text-3xl">🍎</div>
            <div>
              <h1 className="text-2xl font-bold">NutriScan</h1>
              <p className="text-sm text-primary-100">AI-Powered Nutrition Scanner</p>
            </div>
          </div>
          
          <nav className="flex space-x-2">
            <button
              onClick={() => onNavigate('upload')}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                currentView === 'upload' || currentView === 'results'
                  ? 'bg-white text-primary-600 shadow-md'
                  : 'text-white hover:bg-primary-600'
              }`}
            >
              📸 Scan
            </button>
            <button
              onClick={() => onNavigate('history')}
              className={`px-4 py-2 rounded-lg font-medium transition-all relative ${
                currentView === 'history'
                  ? 'bg-white text-primary-600 shadow-md'
                  : 'text-white hover:bg-primary-600'
              }`}
            >
              📊 History
              {mealCount > 0 && (
                <span className="absolute -top-1 -right-1 bg-red-500 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center font-bold">
                  {mealCount > 99 ? '99+' : mealCount}
                </span>
              )}
            </button>
          </nav>
        </div>
      </div>
    </header>
  );
};

export default Header;
