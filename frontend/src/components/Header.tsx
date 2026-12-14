import React from 'react';
import { Camera, History, House } from 'lucide-react';
import { ViewType } from '../types';

interface HeaderProps {
  currentView: ViewType;
  onNavigate: (view: ViewType) => void;
  mealCount: number;
}

const Header: React.FC<HeaderProps> = ({ currentView, onNavigate, mealCount }) => {
  const isHome = currentView === 'home';
  const scanIsActive = currentView === 'upload' || currentView === 'results';

  return (
    <header className={`border-b ${isHome ? 'border-white/10 bg-[#09090B] text-white' : 'border-line bg-canvas text-ink'}`}>
      <div className="mx-auto flex w-full max-w-content flex-col gap-4 px-5 py-4 sm:flex-row sm:items-center sm:justify-between sm:px-10">
        <a
          href="#main-content"
          onClick={(event) => {
            event.preventDefault();
            onNavigate('home');
          }}
          className={`group inline-flex w-fit items-center gap-3 no-underline ${isHome ? 'text-white' : 'text-ink'}`}
          aria-label="NutriScan home"
        >
          <span className={`editorial-title text-3xl ${isHome ? 'text-white' : 'text-ink'}`} aria-hidden="true">n.</span>
          <span className={`block border-l pl-3 ${isHome ? 'border-white/15' : 'border-line'}`}>
            <span className="block text-sm font-semibold leading-tight tracking-wide">NUTRISCAN</span>
            <span className={`mt-1 block text-xs ${isHome ? 'text-white/60' : 'text-muted'}`}>A journal for what you eat</span>
          </span>
        </a>

        <nav aria-label="Main navigation" className="flex items-center gap-5 self-start sm:self-auto sm:gap-6">
          <button
            type="button"
            onClick={() => onNavigate('home')}
            aria-current={isHome ? 'page' : undefined}
            className={`inline-flex min-h-11 items-center gap-2 border-b text-sm transition-colors ${
              isHome ? 'border-[#B9C99F] font-semibold text-white' : 'border-transparent text-muted hover:text-ink'
            }`}
          >
            <House aria-hidden="true" size={16} strokeWidth={1.7} />
            Home
          </button>
          <button
            type="button"
            onClick={() => onNavigate('upload')}
            aria-current={scanIsActive ? 'page' : undefined}
            className={`inline-flex min-h-11 items-center gap-2 border-b text-sm transition-colors ${
              scanIsActive
                ? isHome ? 'border-[#B9C99F] font-semibold text-white' : 'border-botanical font-semibold text-ink'
                : isHome ? 'border-transparent text-white/65 hover:text-white' : 'border-transparent text-muted hover:text-ink'
            }`}
          >
            <Camera aria-hidden="true" size={16} strokeWidth={1.7} />
            Scan
          </button>
          <button
            type="button"
            onClick={() => onNavigate('history')}
            aria-current={currentView === 'history' ? 'page' : undefined}
            aria-label={`History${mealCount > 0 ? `, ${mealCount} saved ${mealCount === 1 ? 'meal' : 'meals'}` : ''}`}
            className={`inline-flex min-h-11 items-center gap-2 border-b text-sm transition-colors ${
              currentView === 'history'
                ? isHome ? 'border-[#B9C99F] font-semibold text-white' : 'border-botanical font-semibold text-ink'
                : isHome ? 'border-transparent text-white/65 hover:text-white' : 'border-transparent text-muted hover:text-ink'
            }`}
          >
            <History aria-hidden="true" size={16} strokeWidth={1.7} />
            History
            {mealCount > 0 && (
              <span aria-hidden="true" className={`ml-0.5 text-xs tabular-nums ${isHome ? 'text-white/60' : 'text-muted'}`}>
                {mealCount > 99 ? '99+' : mealCount}
              </span>
            )}
          </button>
        </nav>
      </div>
    </header>
  );
};

export default Header;
