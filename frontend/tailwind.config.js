/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
    './app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        canvas: '#09090B',
        ink: '#FAFAFA',
        muted: '#A1A1AA',
        botanical: '#10B981',
        danger: '#EF4444',
      },
      maxWidth: {
        content: '1200px',
      },
      boxShadow: {
        subtle: '0 2px 8px rgba(0, 0, 0, 0.1)',
      },
    },
  },
  plugins: [],
}
