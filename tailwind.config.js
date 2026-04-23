module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        background: "var(--background)",
        foreground: "var(--foreground)",
        primary: { DEFAULT: "var(--primary)", foreground: "var(--primary-foreground)" },
        accent: { DEFAULT: "var(--accent)", foreground: "var(--accent-foreground)" },
        muted: { foreground: "var(--muted-foreground)" },
        border: "var(--border)",
        input: "var(--input)",
        ring: "var(--ring)",
        card: { DEFAULT: "var(--card)" },
        "chat-user": { DEFAULT: "var(--chat-user)", fg: "var(--chat-user-fg)" },
        "chat-bot": { DEFAULT: "var(--chat-bot)", fg: "var(--chat-bot-fg)" },
        "gt-gold": "#B3A369",
      },
    },
  },
  plugins: [],
};