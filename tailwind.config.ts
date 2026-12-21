import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        clay: {
          ink: "var(--ink)",
          muted: "var(--muted)",
          primary: "var(--primary)",
          lavender: "var(--lavender)",
          surface: "var(--surface)",
        },
      },
      boxShadow: {
        clay: "var(--shadow-raised)",
        inset: "var(--shadow-inset)",
      },
      borderRadius: {
        clay: "var(--radius-xl)",
      },
    },
  },
  plugins: [],
};

export default config;
