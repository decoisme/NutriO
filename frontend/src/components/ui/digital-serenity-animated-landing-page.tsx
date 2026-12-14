import React, { useRef } from 'react';
import { ArrowDown, ArrowRight, Camera, Clock3, Leaf } from 'lucide-react';

interface DigitalSerenityLandingPageProps {
  onStartScan: () => void;
}

const DigitalSerenityLandingPage: React.FC<DigitalSerenityLandingPageProps> = ({ onStartScan }) => {
  const heroRef = useRef<HTMLElement>(null);

  const handlePointerMove = (event: React.PointerEvent<HTMLElement>) => {
    if (event.pointerType !== 'mouse' || !heroRef.current) return;
    const bounds = heroRef.current.getBoundingClientRect();
    heroRef.current.style.setProperty('--pointer-x', `${event.clientX - bounds.left}px`);
    heroRef.current.style.setProperty('--pointer-y', `${event.clientY - bounds.top}px`);
  };

  return (
    <section
      ref={heroRef}
      onPointerMove={handlePointerMove}
      className="serenity-hero relative isolate flex min-h-[calc(100svh-73px)] flex-col overflow-hidden bg-[#09090B] text-[#F4F4F5]"
    >
      <div className="serenity-grid pointer-events-none absolute inset-0 -z-10" aria-hidden="true" />
      <div className="serenity-glow pointer-events-none absolute inset-0 -z-10" aria-hidden="true" />

      <div className="mx-auto grid w-full max-w-[1440px] flex-1 items-center gap-10 px-5 py-12 sm:px-10 sm:py-16 lg:grid-cols-[1fr_0.92fr] lg:gap-16 lg:px-16 lg:py-20">
        <div className="serenity-rise relative z-10 max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/[0.04] px-3 py-1.5 text-[0.65rem] font-medium uppercase tracking-[0.18em] text-[#D4D4D8]">
            <span className="h-1.5 w-1.5 rounded-full bg-[#F4F4F5]" aria-hidden="true" />
            Nutrition, in focus
          </div>

          <h1 className="mt-7 max-w-2xl font-display text-[clamp(3.25rem,7.4vw,6.8rem)] leading-[0.94] tracking-[-0.055em] text-[#F4F4F5]">
            Eat well.<br />
            <span className="text-[#D4D4D8]">Know more.</span>
          </h1>
          <p className="mt-6 max-w-lg text-base leading-7 text-[#D4D4D8] sm:text-lg sm:leading-8">
            A simple way to understand what’s on your plate. Scan a meal to explore its food match and estimated nutrition.
          </p>

          <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:items-center">
            <button
              type="button"
              onClick={onStartScan}
              className="group inline-flex min-h-14 items-center justify-center gap-3 rounded-full bg-[#F4F4F5] px-6 text-sm font-semibold text-[#09090B] transition-colors hover:bg-[#E4E4E7] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-[#E4E4E7]"
            >
              <Camera aria-hidden="true" size={18} strokeWidth={1.8} />
              Scan your first meal
              <ArrowRight aria-hidden="true" size={17} className="transition-transform group-hover:translate-x-1" />
            </button>
            <span className="inline-flex min-h-12 items-center gap-2 px-2 text-xs text-[#AAB4A9]">
              <Clock3 aria-hidden="true" size={14} /> A few moments to get started
            </span>
          </div>

          <div className="mt-12 flex flex-wrap items-center gap-x-6 gap-y-3 border-t border-white/10 pt-5 text-xs text-[#A1A1AA]">
            <span className="inline-flex items-center gap-2"><Leaf aria-hidden="true" size={14} className="text-[#D4D4D8]" /> Food recognition</span>
            <span className="hidden h-3 w-px bg-white/15 sm:block" aria-hidden="true" />
            <span>Nutrition values are estimates</span>
          </div>
        </div>

        <div className="serenity-rise relative mx-auto w-full max-w-[600px] lg:justify-self-end" style={{ animationDelay: '120ms' }}>
          <div className="relative overflow-hidden rounded-[1.75rem] border border-white/10 bg-white/[0.025] p-2 shadow-[0_28px_90px_rgba(0,0,0,0.28)]">
            <div className="relative aspect-[4/4.35] overflow-hidden rounded-[1.05rem] bg-[#191A1D] sm:aspect-[4/3.7]">
              <img
                src="https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=1400&q=85"
                alt="A colorful fresh meal in a bowl"
                className="h-full w-full object-cover"
                fetchPriority="high"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-transparent to-black/10" aria-hidden="true" />
              <div className="absolute left-5 top-5 inline-flex items-center gap-2 rounded-full border border-white/20 bg-black/55 px-3 py-2 text-xs font-medium text-white backdrop-blur-sm sm:left-7 sm:top-7">
                <span className="h-1.5 w-1.5 rounded-full bg-[#D4D4D8]" aria-hidden="true" />
                A closer look at your meal
              </div>
              <div className="absolute inset-x-5 bottom-5 flex items-end justify-between gap-4 sm:inset-x-7 sm:bottom-7">
                <div>
                  <p className="text-[0.65rem] font-semibold uppercase tracking-[0.16em] text-white/75">The everyday ritual</p>
                  <p className="mt-1 font-display text-2xl text-white sm:text-3xl">Start with one plate.</p>
                </div>
                <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full border border-white/30 bg-white/10 text-white backdrop-blur-sm" aria-hidden="true">
                  <ArrowDown size={18} />
                </div>
              </div>
            </div>
          </div>
          <p className="mt-3 flex items-center justify-between px-1 text-[0.65rem] uppercase tracking-[0.14em] text-[#AAB4A9]">
            <span>Food, understood</span>
            <span>01 / Begin</span>
          </p>
        </div>
      </div>

      <div className="serenity-rise mx-auto grid w-full max-w-[1440px] grid-cols-1 border-t border-white/10 px-5 sm:grid-cols-3 sm:px-10 lg:px-16" style={{ animationDelay: '220ms' }}>
        {[
          ['01', 'Photograph your meal'],
          ['02', 'Review the food match'],
          ['03', 'Explore estimated nutrition']
        ].map(([number, label]) => (
          <div key={number} className="flex items-center gap-4 border-b border-white/10 py-4 last:border-b-0 sm:border-b-0 sm:border-r sm:px-5 sm:first:pl-0 sm:last:border-r-0 sm:last:pr-0">
            <span className="font-mono text-[0.65rem] text-[#D4D4D8]">{number}</span>
            <span className="text-xs text-[#C0C7BE]">{label}</span>
          </div>
        ))}
      </div>

      <style>{`
        .serenity-grid {
          background-image: linear-gradient(rgba(225, 236, 220, 0.035) 1px, transparent 1px), linear-gradient(90deg, rgba(225, 236, 220, 0.035) 1px, transparent 1px);
          background-size: 64px 64px;
          mask-image: linear-gradient(to bottom, black, transparent 95%);
        }
        .serenity-glow {
          background: radial-gradient(440px circle at var(--pointer-x, 70%) var(--pointer-y, 42%), rgba(185, 201, 159, 0.09), transparent 72%);
          transition: background-position 120ms ease-out;
        }
        .serenity-rise {
          animation: serenity-rise-in 750ms cubic-bezier(0.2, 0.7, 0.2, 1) both;
        }
        @keyframes serenity-rise-in {
          from { opacity: 0; transform: translateY(16px); }
          to { opacity: 1; transform: translateY(0); }
        }
        @media (prefers-reduced-motion: reduce) {
          .serenity-rise { animation: none; }
        }
      `}</style>
    </section>
  );
};

export default DigitalSerenityLandingPage;
