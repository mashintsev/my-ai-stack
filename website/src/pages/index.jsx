import React, {useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {usePluginData} from '@docusaurus/useGlobalData';
import {categoryLabels, statusLabels, formatDate} from '../catalog';

export default function CatalogPage() {
  const {items, categories, statuses} = usePluginData('stack-catalog');
  const [category, setCategory] = useState('');
  const [status, setStatus] = useState('');
  const [query, setQuery] = useState('');
  const terms = query.toLocaleLowerCase('ru').trim().split(/\s+/).filter(Boolean);
  const categoryItems = items.filter((item) => !category || item.category === category);
  const visible = categoryItems.filter((item) => {
    const haystack = [item.title, item.slug, item.summary, ...item.tags]
      .join(' ').toLocaleLowerCase('ru');
    return (!status || item.status === status) && terms.every((term) => haystack.includes(term));
  });
  const filtered = Boolean(category || status || query);
  const activeCount = items.filter((item) => item.status === 'adopted').length;
  const evaluatingCount = items.filter((item) => item.status === 'evaluating').length;

  return (
    <Layout title="Каталог технологий" description="Каталог технологий для AI-разработки">
      <main className="catalog-shell">
        <header className="catalog-hero">
          <div>
            <h1>Каталог технологий</h1>
            <p>Инструменты, агенты и практики для AI-разработки</p>
          </div>
          <dl className="catalog-totals">
            <div><dt>Решений</dt><dd>{items.length}</dd></div>
            <div><dt>Используем</dt><dd>{activeCount}</dd></div>
            <div><dt>Оцениваем</dt><dd>{evaluatingCount}</dd></div>
          </dl>
        </header>

        <div className="catalog-layout">
          <div className="catalog-toolbar">
            <label className="catalog-search">
              <span className="sr-only">Поиск по каталогу</span>
              <span className="search-icon" aria-hidden="true" />
              <input type="search" value={query} placeholder="Название, описание или тег"
                onChange={(event) => setQuery(event.target.value)} />
            </label>
            <p className="result-count" role="status">Найдено {visible.length} из {items.length}</p>
            {filtered && <button className="reset-filters" type="button"
              onClick={() => {setCategory(''); setStatus(''); setQuery('');}}>Сбросить</button>}
          </div>
          <aside className="catalog-facets" aria-label="Фильтры каталога">
            <h2>Категории</h2>
            <div className="catalog-categories">
              {['', ...categories].map((key) => (
                <button type="button" className="category-button" key={key}
                  aria-pressed={category === key} onClick={() => setCategory(key)}>
                  <span>{categoryLabels[key] || 'Все решения'}</span>
                  <span className="category-count">{key ? items.filter((item) => item.category === key).length : items.length}</span>
                </button>
              ))}
            </div>
            <label htmlFor="catalog-status">Статус</label>
            <select id="catalog-status" value={status} onChange={(event) => setStatus(event.target.value)}>
              <option value="">Все статусы</option>
              {statuses.map((key) => <option key={key} value={key}>{statusLabels[key]}</option>)}
            </select>
          </aside>

          <section className="catalog-results" aria-label="Решения">
            {visible.length > 0 ? (
              <ul className="catalog-list">
                {visible.map((item) => (
                  <li key={item.path} className="catalog-entry">
                    <div className="entry-content">
                      <span className="entry-category">{categoryLabels[item.category]}</span>
                      <h2><Link to={item.route}>{item.title}</Link></h2>
                      <p>{item.summary}</p>
                      {item.tags?.length > 0 && <ul className="entry-tags" aria-label="Теги">
                        {item.tags.map((tag) => <li key={tag}>{tag}</li>)}
                      </ul>}
                    </div>
                    <div className="entry-meta">
                      <span className="status-chip" data-status={item.status}>{statusLabels[item.status]}</span>
                      <span>Пересмотр <time dateTime={item.review_by}>{formatDate(item.review_by)}</time></span>
                    </div>
                  </li>
                ))}
              </ul>
            ) : <p className="catalog-empty">По выбранным фильтрам ничего не найдено.</p>}
          </section>
        </div>
      </main>
    </Layout>
  );
}
