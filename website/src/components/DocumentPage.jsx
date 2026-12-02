import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {usePluginData} from '@docusaurus/useGlobalData';
import Markdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeSlug from 'rehype-slug';
import {categoryLabels, statusLabels, formatDate} from '../catalog';

function MarkdownLink({href, children, path, routes}) {
  if (!href) return <>{children}</>;
  if (href.startsWith('#')) return <a href={href}>{children}</a>;

  const origin = 'https://catalog.invalid';
  const url = new URL(href, origin + '/' + path);
  if (url.origin !== origin) return <a href={href}>{children}</a>;
  const target = url.pathname.slice(1);
  const route = routes[target] || routes[target.replace(/\/?$/, '/README.md')];
  return route ? <Link to={route + url.hash}>{children}</Link> : <>{children}</>;
}

export default function DocumentPage({data: {document, card}}) {
  const {routes} = usePluginData('stack-catalog');
  const isCard = document.route === card?.route;

  return (
    <Layout title={isCard || !card ? document.title : document.title + ' · ' + card.title}
      description={isCard ? card.summary : undefined}>
      <main className="catalog-shell document-shell">
        <nav className="document-crumbs" aria-label="Хлебные крошки">
          <Link to="/">Каталог</Link>
          {card && !isCard && <><span aria-hidden="true">/</span><Link to={card.route}>{card.title}</Link></>}
          <span aria-hidden="true">/</span><span aria-current="page">{document.title}</span>
        </nav>
        <header className="document-heading">
          {card && <div className="document-kicker">
            <span>{categoryLabels[card.category]}</span>
            <span className="status-chip" data-status={card.status}>{statusLabels[card.status]}</span>
          </div>}
          <h1>{document.title}</h1>
          {isCard && <p>{card.summary}</p>}
        </header>
        <div className="document-layout">
          <article className="markdown document-content">
            <Markdown skipHtml remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSlug]}
              components={{
                a: ({href, children}) => <MarkdownLink href={href} path={document.path} routes={routes}>{children}</MarkdownLink>,
              }}>
              {document.markdown}
            </Markdown>
          </article>
          <aside className="document-aside" aria-label={card ? 'О решении' : 'Справка'}>
            {card ? <>
              <h2>О решении</h2>
              <dl className="document-meta">
                {card.license && <div><dt>Лицензия</dt><dd>{card.license.replace(/^"|"$/g, '')}</dd></div>}
                {card.version_tested && <div><dt>Проверенная версия</dt><dd>{card.version_tested}</dd></div>}
                <div><dt>Пересмотр</dt><dd><time dateTime={card.review_by}>{formatDate(card.review_by)}</time></dd></div>
                {document.status && <div><dt>Статус ADR</dt><dd><code>{document.status}</code></dd></div>}
                {document.date && <div><dt>Дата ADR</dt><dd><time dateTime={document.date}>{formatDate(document.date)}</time></dd></div>}
              </dl>
              {card.documents.length > 0 && <nav aria-label="Материалы решения">
                {card.documents.map(({path, title}) => (
                  <Link key={path} to={routes[path]} aria-current={document.path === path ? 'page' : undefined}>{title}</Link>
                ))}
              </nav>}
            </> : <>
              <h2>Справка</h2>
              <nav aria-label="Документация каталога">
                <Link to="/docs/process">Жизненный цикл</Link>
                <Link to="/docs/anonymization">Анонимизация</Link>
                <Link to="/docs/metrics">Метрики</Link>
              </nav>
            </>}
          </aside>
        </div>
      </main>
    </Layout>
  );
}
