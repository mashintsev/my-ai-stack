# my-ai-stack

Личный каталог инструментов, тулинга, подходов и фреймворков для AI-разработки:
AI-assisted SDLC (ASDLC), агенты, оркестрация, практики.

Каждое решение в каталоге проходит один и тот же путь:

1. **Описание** — что это, зачем, ссылки на первоисточник.
2. **ADR** — почему решили попробовать / принять / отклонить, с альтернативами.
3. **Адаптация** — конфиги, промпты, скиллы, скрипты, доработанные под себя.
4. **Примеры** — воспроизводимые примеры работы.
5. **Результаты** — что получилось после применения в реальных проектах.
   Публикуются **только агрегированная статистика и очень общее описание**,
   без названий проектов, компаний, людей и кода (см. [политику анонимизации](docs/anonymization.md)).

Сводная таблица: **[CATALOG.md](CATALOG.md)** (генерируется автоматически).

[Стек LangChain и альтернативы](docs/langchain-stack.md).

## Структура

```
solutions/                 # каталог решений
  tools/                   # отдельные инструменты (CLI, IDE-агенты, MCP-серверы, ...)
  frameworks/              # фреймворки и SDK для агентов
  agents/                  # готовые агенты, сабагенты, их конфигурации
  orchestration/           # мультиагентная оркестрация, воркфлоу, пайплайны
  asdlc/                   # AI в SDLC: ревью, тесты, CI, планирование, релизы
  practices/               # подходы и методики (prompting, context engineering, evals, ...)
    <category>/<slug>/
      README.md            # карточка решения (frontmatter → CATALOG.md)
      adr/0001-<slug>.md   # ADR: решение о внедрении (+ последующие ADR)
      adapted/             # адаптированные конфиги, промпты, скиллы, скрипты
      examples/            # примеры работы
      results.md           # анонимизированные результаты применения
docs/
  adr/                     # ADR про сам репозиторий
  sources/                 # разборы статей и документов для пополнения стека
  products/                # продуктовые, рыночные и технические разборы
  process.md               # жизненный цикл решения и статусы
  anonymization.md         # правила публикации результатов
  metrics.md               # словарь стандартных метрик
templates/solution/        # шаблоны карточки, ADR, результатов
scripts/                   # new-solution, catalog, check-anonymization
website/                   # сайт каталога на Docusaurus
.agents/skills/            # исходники общих скиллов Codex и Claude Code
.claude/skills/            # ссылки на эти скиллы для Claude Code
```

## Быстрый старт

```bash
make setup                                   # включить pre-commit хук анонимизации
make new CAT=tools SLUG=foo TITLE="Foo"      # завести новое решение из шаблона
make catalog                                 # пересобрать CATALOG.md
make check                                   # проверка анонимизации и каталога
```

В Claude Code те же действия доступны через скиллы:
`/add-solution`, `/add-source`, `/add-product`, `/write-adr`, `/record-results`, `/catalog-sync`.

Для разбора продукта укажи название или ссылку в `$add-product` (Codex) или
`/add-product` (Claude Code). Разбор охватывает функции, рынок и реализацию.

## Сайт каталога

Для локального запуска нужны Node.js 20 или новее, pnpm 10 и Python 3.

```bash
pnpm --dir website install --frozen-lockfile
pnpm --dir website start
```

Сайт будет доступен по адресу [http://localhost:3000](http://localhost:3000).
Карточки, ADR и результаты берутся из `solutions/`. Новые записи и изменения
попадают на сайт при пересборке. Сайт проверяет анонимизацию всех выводимых
Markdown-файлов, включая ещё не добавленные в Git.

Команда `pnpm --dir website build` собирает статические файлы в
`website/build/`. Для размещения на хостинге укажи `SITE_URL` (адрес сайта)
и `SITE_BASE_URL` (путь с начальным и конечным слешем, по умолчанию `/`).

## Статусы

`candidate` → `evaluating` → `adopted` | `hold` | `rejected` → `retired`.
Подробнее — [docs/process.md](docs/process.md).
