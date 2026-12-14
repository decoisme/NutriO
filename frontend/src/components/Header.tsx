import React, { useEffect, useState } from 'react';
import { motion, useMotionValue, useSpring } from 'framer-motion';
import { ArrowUpRight, Camera, History, House, Brain, Package } from 'lucide-react';
import { ViewType } from '../types';

interface HeaderProps {
  currentView: ViewType;
  onNavigate: (view: ViewType) => void;
  mealCount: number;
}

interface NavItemProps {
  label: string;
  view: ViewType;
  active: boolean;
  number: string;
  count?: number;
  onNavigate: (view: ViewType) => void;
  compact: boolean;
}

const icons = { 
  home: House, 
  upload: Camera, 
  history: History,
  explainable: Brain,
  multi: Package,
  results: Camera
};

const NavItem: React.FC<NavItemProps> = ({ label, view, active, number, count, onNavigate, compact }) => {
  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const springX = useSpring(x, { stiffness: 240, damping: 18, mass: 0.25 });
  const springY = useSpring(y, { stiffness: 240, damping: 18, mass: 0.25 });
  const Icon = icons[view as keyof typeof icons] || Camera; // Fallback to Camera if undefined

  const handlePointerMove = (event: React.PointerEvent<HTMLButtonElement>) => {
    if (event.pointerType !== 'mouse') return;
    const bounds = event.currentTarget.getBoundingClientRect();
    x.set((event.clientX - bounds.left - bounds.width / 2) * 0.12);
    y.set((event.clientY - bounds.top - bounds.height / 2) * 0.12);
  };

  const resetMagnet = () => { x.set(0); y.set(0); };

  return (
    <motion.button
      type="button"
      onClick={() => onNavigate(view)}
      onPointerMove={handlePointerMove}
      onPointerLeave={resetMagnet}
      style={{ x: springX, y: springY }}
      aria-current={active ? 'page' : undefined}
      aria-label={count !== undefined ? `${label}, ${count} saved ${count === 1 ? 'meal' : 'meals'}` : label}
      className={`relative z-0 inline-flex min-h-9 items-center justify-center gap-1.5 rounded-full px-2 text-xs font-medium transition-colors sm:min-h-10 sm:gap-2 sm:px-4 ${active ? 'text-black' : 'text-white/60 hover:text-white'}`}
    >
      {active && <motion.span layoutId="nutrio-active-nav" className="absolute inset-0 -z-10 rounded-full bg-white shadow-[0_2px_12px_rgba(255,255,255,0.18)]" transition={{ type: 'spring', stiffness: 420, damping: 34 }} />}
      <Icon aria-hidden="true" size={15} strokeWidth={1.8} />
      <motion.span animate={{ opacity: compact ? 0 : 1, width: compact ? 0 : 'auto' }} transition={{ duration: 0.18 }} className="hidden overflow-hidden whitespace-nowrap sm:block">
        {label}
      </motion.span>
      {count !== undefined && count > 0 && <span className={`font-mono text-[0.6rem] tabular-nums ${active ? 'text-black/55' : 'text-white/45'}`}>{count > 99 ? '99+' : count}</span>}
      {!compact && <span className={`hidden font-mono text-[0.58rem] tabular-nums sm:inline ${active ? 'text-black/40' : 'text-white/35'}`}>{number}</span>}
    </motion.button>
  );
};

const Header: React.FC<HeaderProps> = ({ currentView, onNavigate, mealCount }) => {
  const [compact, setCompact] = useState(false);
  const [scrollProgress, setScrollProgress] = useState(0);
  const isHome = currentView === 'home';
  const scanIsActive = currentView === 'upload' || currentView === 'results';
  const circumference = 2 * Math.PI * 8;

  useEffect(() => {
    const updateScroll = () => {
      const scrollable = document.documentElement.scrollHeight - window.innerHeight;
      setCompact(window.scrollY > 100);
      setScrollProgress(scrollable > 0 ? Math.min(1, Math.max(0, window.scrollY / scrollable)) : 0);
    };
    updateScroll();
    window.addEventListener('scroll', updateScroll, { passive: true });
    window.addEventListener('resize', updateScroll);
    return () => {
      window.removeEventListener('scroll', updateScroll);
      window.removeEventListener('resize', updateScroll);
    };
  }, []);

  const links: Omit<NavItemProps, 'onNavigate' | 'compact'>[] = [
    { label: 'Home', view: 'home', active: isHome, number: '01' },
    { label: 'Scan', view: 'upload', active: scanIsActive, number: '02' },
    { label: 'History', view: 'history', active: currentView === 'history', number: '03', count: mealCount },
  ];

  const advancedLinks = [
    { label: 'Visual Analysis', view: 'explainable' as ViewType, active: currentView === 'explainable', number: '04' },
    { label: 'Multi Detect', view: 'multi' as ViewType, active: currentView === 'multi', number: '05' },
  ];

  return (
    <>
      <motion.header
        initial={false}
        animate={{ y: compact ? -2 : 0 }}
        transition={{ type: 'spring', stiffness: 320, damping: 30 }}
        className="fixed left-1/2 top-3 z-50 w-fit max-w-[calc(100%-1.5rem)] -translate-x-1/2 sm:top-5"
      >
        <motion.div
          initial={false}
          animate={{ height: compact ? 58 : 70, paddingLeft: compact ? 14 : 20, paddingRight: compact ? 10 : 14 }}
          transition={{ type: 'spring', stiffness: 320, damping: 30 }}
          className="mx-auto flex w-max max-w-full items-center justify-center gap-2 rounded-full border border-white/10 bg-[#09090B]/75 text-white shadow-[0_12px_48px_rgba(0,0,0,0.38)] backdrop-blur-md sm:gap-4"
        >
          <a href="#main-content" onClick={(event) => { event.preventDefault(); onNavigate('home'); }} className="group inline-flex min-w-0 shrink-0 items-center gap-2.5 no-underline" aria-label="NutriO home">
            <span className="flex h-9 w-9 items-center justify-center rounded-full border border-white/15 bg-white/[0.06] font-display text-lg leading-none transition-colors group-hover:bg-white group-hover:text-black">N</span>
            <span className="block">
              <span className="block text-sm font-bold leading-none tracking-[0.1em]">NutriO</span>
              <motion.span animate={{ opacity: compact ? 0 : 1, height: compact ? 0 : 12 }} transition={{ duration: 0.18 }} className="mt-1 hidden overflow-hidden whitespace-nowrap text-[0.55rem] uppercase tracking-[0.14em] text-white/40 sm:block">Food intelligence</motion.span>
            </span>
          </a>

          <nav aria-label="Main navigation" className="flex items-center gap-0.5 rounded-full border border-white/[0.07] bg-black/25 p-0.5 sm:gap-1 sm:p-1">
            {links.map((link) => <NavItem key={link.view} {...link} onNavigate={onNavigate} compact={compact} />)}
            
            {/* Advanced Features - Always show on desktop, hide when compact on scroll */}
            <div className={`hidden lg:flex items-center gap-0.5 transition-opacity ${compact ? 'opacity-0 pointer-events-none' : 'opacity-100'}`}>
              <div className="h-6 w-px bg-white/10 mx-1" />
              {advancedLinks.map((link) => (
                <NavItem key={link.view} {...link} onNavigate={onNavigate} compact={false} />
              ))}
            </div>
          </nav>

          <motion.button type="button" onClick={() => onNavigate('upload')} whileTap={{ scale: 0.96 }} className="group relative inline-flex h-10 shrink-0 items-center justify-center gap-2 overflow-hidden rounded-full bg-white px-3 text-xs font-semibold text-black transition-colors hover:bg-zinc-200 sm:px-5">
            <motion.span aria-hidden="true" className="pointer-events-none absolute inset-y-0 -left-1/2 w-1/3 -skew-x-12 bg-gradient-to-r from-transparent via-black/10 to-transparent" animate={{ x: ['0%', '520%'] }} transition={{ duration: 3.5, repeat: Infinity, repeatDelay: 2, ease: 'easeInOut' }} />
            <Camera aria-hidden="true" size={15} />
            <span className="hidden sm:inline">Scan a meal</span>
            <span className="sm:hidden">Scan</span>
            <motion.svg width="20" height="20" viewBox="0 0 20 20" className={`${compact ? 'block' : 'hidden'} -mr-1`} aria-label={`${Math.round(scrollProgress * 100)}% page progress`}>
              <circle cx="10" cy="10" r="8" fill="none" stroke="rgba(0,0,0,0.15)" strokeWidth="1.5" />
              <motion.circle cx="10" cy="10" r="8" fill="none" stroke="#09090B" strokeWidth="1.5" strokeLinecap="round" strokeDasharray={circumference} strokeDashoffset={circumference * (1 - scrollProgress)} transform="rotate(-90 10 10)" />
            </motion.svg>
            <ArrowUpRight aria-hidden="true" size={14} className="hidden opacity-60 sm:block" />
          </motion.button>
        </motion.div>
      </motion.header>
      <div aria-hidden="true" className="h-[5.5rem] sm:h-24" />
    </>
  );
};

export default Header;
