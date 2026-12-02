module.exports = {
  title: 'My AI Stack',
  tagline: 'Каталог технологий для AI-разработки',
  url: process.env.SITE_URL || 'http://localhost:3000',
  baseUrl: process.env.SITE_BASE_URL || '/',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  i18n: {defaultLocale: 'ru', locales: ['ru']},
  presets: [
    ['classic', {docs: false, blog: false, theme: {customCss: './src/css/custom.css'}}],
  ],
  plugins: ['./catalog-plugin.js'],
  themeConfig: {
    colorMode: {defaultMode: 'dark', respectPrefersColorScheme: false},
    navbar: {
      title: 'My AI Stack',
      items: [
        {to: '/', label: 'Каталог', position: 'left', exact: true},
        {to: '/docs/process', label: 'Жизненный цикл', position: 'left'},
      ],
    },
  },
};
