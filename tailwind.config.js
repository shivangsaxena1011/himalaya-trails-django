/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./templates/**/*.html", "./static/js/**/*.js"],
  theme: {
    extend: {
      colors: {
        primary: "var(--brand-primary)",
        "primary-dark": "var(--brand-primary-dark)",
        accent: "var(--brand-accent)",
        bg: "var(--brand-bg)",
        surface: "var(--brand-surface)",
        ink: "var(--brand-ink)",
        muted: "var(--brand-muted)",
        border: "var(--brand-border)",
      },
      fontFamily: {
        heading: "var(--brand-font-heading)",
        body: "var(--brand-font-body)",
      },
    },
  },
  plugins: [],
};
