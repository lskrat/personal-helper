/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'brand-cream': '#FDFBF7',
        'brand-pink': '#FFB7B2',
        'brand-green': '#B2E2D2',
        'brand-blue': '#AEC6CF',
      },
      borderRadius: {
        'card': '24px',
      }
    },
  },
  plugins: [],
}

