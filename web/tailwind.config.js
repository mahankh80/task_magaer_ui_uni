/** @type {import('tailwindcss').Config} */
export default {
  darkMode: "class",
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["Vazirmatn", "system-ui", "sans-serif"],
      },
      colors: {
        surface: {
          DEFAULT: "#0c0f1a",
          raised: "#12182b",
          card: "rgba(255, 255, 255, 0.04)",
        },
        accent: {
          DEFAULT: "#7c6cf6",
          glow: "#a78bfa",
          muted: "#5b4fd4",
        },
      },
      boxShadow: {
        glow: "0 0 40px -8px rgba(124, 108, 246, 0.45)",
        card: "0 8px 32px rgba(0, 0, 0, 0.35)",
      },
      animation: {
        "pulse-slow": "pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite",
        shimmer: "shimmer 2.5s linear infinite",
      },
      keyframes: {
        shimmer: {
          "0%": { backgroundPosition: "-200% 0" },
          "100%": { backgroundPosition: "200% 0" },
        },
      },
    },
  },
  plugins: [],
};
