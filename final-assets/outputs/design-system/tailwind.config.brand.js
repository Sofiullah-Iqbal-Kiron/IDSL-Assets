// Tailwind CSS v3 Brand Preset — Isaac Digital Solution Lab (IDSL)
// Usage in tailwind.config.js: presets: [require('./brand-kit/design-system/tailwind.config.brand.js')]

module.exports = {
  darkMode: ['class', '[data-theme="dark"]'],
  theme: {
    extend: {
      colors: {
        idsl: {
          navy: '#0E2148',
          'navy-deep': '#081226',
          'navy-elevated': '#152D5E',
          cyan: '#18A4E0',
          'cyan-bright': '#38BDF8',
          'cyan-deep': '#0369A1',
          orange: '#FF7A1C',
          'orange-bright': '#FF8F3F',
          'orange-deep': '#C2410C',
          slate: '#475569',
        },
      },
      fontFamily: {
        sans: ['Manrope', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'],
        mono: ['JetBrains Mono', 'ui-monospace', 'SFMono-Regular', 'Menlo', 'monospace'],
        bangla: ['Hind Siliguri', 'Noto Sans Bengali', 'Manrope', 'sans-serif'],
      },
    },
  },
};
