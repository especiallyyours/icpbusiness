/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./src/index.html', './src/404.built.html', './src/app.js', './build.py'],
  theme: {
    extend: {
      fontFamily: { sans: ['Inter', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'] },
      colors: { hero: '#0b1120', brand: '#2563eb', cyan: '#3FD0F0' },
    },
  },
  plugins: [],
};
