const config = {
  title: 'AI Stack',
  tagline: 'Инструменты, решения и опыт AI-разработки',
  url: 'https://mashintsev.github.io', // anon-ok: public deployment address
  baseUrl: '/my-ai-stack/',
  organizationName: 'mashintsev', // anon-ok: public GitHub Pages configuration
  projectName: 'my-ai-stack',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  i18n: {defaultLocale: 'ru', locales: ['ru']},
  markdown: {format: 'md', hooks: {onBrokenMarkdownLinks: 'throw'}},
  presets: [['classic', {
    docs: {path: 'docs', routeBasePath: '/', sidebarPath: './sidebars.js'},
    blog: false,
    theme: {customCss: './src/css/custom.css'},
  }]],
  themeConfig: {
    navbar: {title: 'AI Stack', items: [
      {to: '/CATALOG', label: 'Каталог', position: 'left'},
      {to: '/docs/process', label: 'Процесс', position: 'left'},
      {href: 'https://github.com/mashintsev/my-ai-stack', label: 'GitHub', position: 'right'}, // anon-ok: public source repository
    ]},
    footer: {style: 'dark', copyright: 'AI Stack · Каталог инструментов и практик'},
  },
};
module.exports = config;
