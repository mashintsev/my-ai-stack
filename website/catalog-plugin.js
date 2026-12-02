const {execFileSync} = require('node:child_process');
const path = require('node:path');

const repository = path.resolve(__dirname, '..');

module.exports = function catalogPlugin(context) {
  return {
    name: 'stack-catalog',
    getPathsToWatch() {
      return [
        path.join(repository, 'solutions/**/*.md'),
        path.join(repository, 'docs/*.md'),
      ];
    },
    loadContent() {
      const payload = execFileSync('python3', ['scripts/site_catalog.py'], {
        cwd: repository,
        encoding: 'utf8',
        maxBuffer: 8 * 1024 * 1024,
      });
      return JSON.parse(payload);
    },
    async contentLoaded({content, actions}) {
      const {items, documents, routes, categories, statuses} = content;
      const cards = new Map(items.map((item) => [item.path, item]));
      actions.setGlobalData({items, routes, categories, statuses});

      await Promise.all(documents.map(async (document) => {
        const data = await actions.createData(
          document.path.replaceAll('/', '--') + '.json',
          JSON.stringify({document, card: cards.get(document.card)}),
        );
        actions.addRoute({
          path: context.baseUrl + document.route.slice(1),
          component: '@site/src/components/DocumentPage.jsx',
          exact: true,
          modules: {data},
        });
      }));
    },
  };
};
