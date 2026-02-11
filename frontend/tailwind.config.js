/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts}",
  ],
  theme: {
    extend: {
      colors: {
        'dashboard-bg': '#0a1929',
        'dashboard-card': '#132f4c',
        'dashboard-border': '#1e4976',
        'neon-blue': '#00d4ff',
        'neon-green': '#00ff88',
        'neon-yellow': '#ffeb3b',
        'neon-orange': '#ff9800',
        'neon-red': '#ff5252',
      }
    },
  },
  plugins: [],
}