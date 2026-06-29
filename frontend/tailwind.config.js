/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        slate: {
          850: '#151e2e',
          900: '#0f172a',
          950: '#020617',
        },
        cyber: {
          dark: '#0a0e27',
          darker: '#050714',
          accent: '#00f0ff',
          purple: '#7c3aed',
          pink: '#ec4899',
          green: '#10b981',
        }
      },
      backgroundImage: {
        'cyber-gradient': 'linear-gradient(135deg, #020617 0%, #0f172a 50%, #020617 100%)',
        'glass-gradient': 'linear-gradient(135deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.02) 100%)',
        'glow-gradient': 'radial-gradient(circle, rgba(0,240,255,0.1) 0%, transparent 70%)',
      },
      animation: {
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'float': 'float 6s ease-in-out infinite',
        'glow': 'glow 2s ease-in-out infinite alternate',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-20px)' },
        },
        glow: {
          'from': { boxShadow: '0 0 20px rgba(0,240,255,0.2)' },
          'to': { boxShadow: '0 0 40px rgba(0,240,255,0.4)' },
        }
      }
    },
  },
  plugins: [],
}
