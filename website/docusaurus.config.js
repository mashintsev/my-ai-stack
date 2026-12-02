const config = {
  title: 'AI Stack',
  tagline: 'Инструменты, решения и опыт AI-разработки',
  url: process.env.SITE_URL || (process.env.GITHUB_ACTIONS ? 'https://mashintsev.github.io' : 'http://localhost:3000'), // anon-ok: public deployment address
  baseUrl: process.env.SITE_BASE_URL || (process.env.GITHUB_ACTIONS ? '/my-ai-stack/' : '/'),
  organizationName: 'mashintsev', // anon-ok: public GitHub Pages configuration
  projectName: 'my-ai-stack',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  i18n: {defaultLocale: 'ru', locales: ['ru']},
  markdown: {format: 'md', hooks: {onBrokenMarkdownLinks: 'throw'}},
  presets: [['classic', {
    docs: {path: 'docs', routeBasePath: '/reference', sidebarPath: './sidebars.js'},
    blog: false,
    theme: {customCss: './src/css/custom.css'},
  }]],
  plugins: ['./catalog-plugin.js'],
  themeConfig: {
    colorMode: {defaultMode: 'dark', respectPrefersColorScheme: false},
    navbar: {title: 'AI Stack', items: [
      {to: '/', exact: true, label: 'Каталог', position: 'left'},
      {to: '/docs/process', label: 'Процесс', position: 'left'},
      {to: '/reference', label: 'Документация', position: 'left'},
      {href: 'https://github.com/mashintsev/my-ai-stack', label: 'GitHub', position: 'right'}, // anon-ok: public source repository
    ]},
    footer: {style: 'dark', copyright: 'AI Stack · Каталог инструментов и практик'},
  },
};
module.exports = config;
