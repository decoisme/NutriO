/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}", "./public/index.html"],
  theme: {
    extend: {
      colors: {
        canvas: '#09090B',
        surface: '#111214',
        raised: '#191A1D',
        ink: '#F4F4F5',
        muted: '#A1A1AA',
        line: '#292A2E',
        accent: '#F4F4F5',
        accentSoft: '#D4D4D8',
        botanical: '#F4F4F5',
        sage: '#27272A',
        citrus: '#3F3F46',
        danger: '#F87171',
        primary: {
          50: '#FAFAFA',
          100: '#F4F4F5',
          200: '#E4E4E7',
          300: '#D4D4D8',
          400: '#A1A1AA',
          500: '#71717A',
          600: '#52525B',
          700: '#3F3F46',
          800: '#27272A',
          900: '#18181B'
        }
      },
      fontFamily: {
        sans: ['DM Sans', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'sans-serif'],
        display: ['DM Serif Display', 'Georgia', 'serif']
      },
      fontSize: {
        'editorial-xl': ['clamp(2.5rem, 6vw, 5rem)', { lineHeight: '0.98', letterSpacing: '-0.045em' }],
        'editorial-lg': ['clamp(2rem, 4vw, 3.5rem)', { lineHeight: '1.05', letterSpacing: '-0.035em' }]
      },
      maxWidth: {
        content: '76rem',
        reading: '48rem'
      },
      borderRadius: {
        control: '0.5rem',
        panel: '0.75rem'
      },
      boxShadow: {
        subtle: '0 1px 2px rgb(0 0 0 / 18%), 0 12px 32px rgb(0 0 0 / 12%)'
      },
      transitionDuration: {
        fast: '150ms'
      }
    }
  },
  plugins: []
};
