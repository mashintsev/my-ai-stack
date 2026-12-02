---
title: CodeGraph
slug: codegraph
category: tools
status: candidate
tags: [mcp, code-intelligence, knowledge-graph, context-engineering, claude-code, cursor, codex]
homepage: https://colbymchenry.github.io/codegraph/
license: MIT
version_tested:
added: 2026-11-24
review_by: 2027-02-22
summary: Локальный предындексированный граф кода (tree-sitter + SQLite), который отдаёт агентам контекст через MCP вместо поиска grep/Read.
---

# CodeGraph

## Что это

Open-source CLI и MCP-сервер (MIT, TypeScript с ядром на Rust; npm-пакет
`@colbymchenry/codegraph`). Парсит исходники через tree-sitter, извлекает
символы (функции, классы, методы) и связи (вызовы, импорты, наследование,
реализации), резолвит ссылки между файлами и складывает граф в локальную
SQLite-базу `.codegraph/codegraph.db` с полнотекстовым поиском FTS5.
Работает полностью локально, индекс обновляется автоматически по изменениям
файлов (file watcher).

- `codegraph install` — прописывает MCP-сервер в установленные агенты:
  Claude Code, Cursor, Codex CLI, opencode, Gemini CLI, GitHub Copilot, Kiro,
  Windsurf и др.;
- `codegraph init` — строит индекс проекта;
- `codegraph uninstall` / `uninit` — откат конфигурации агентов и индекса.

Основной MCP-инструмент — `codegraph_explore`: на вопрос «как работает X /
как X доходит до Y» возвращает исходный код релевантных символов, пути вызовов
между ними и оценку blast radius. Остальные (`codegraph_search`,
`codegraph_callers`, `codegraph_callees`, `codegraph_impact`, …) по умолчанию
скрыты, но доступны. Заявлена поддержка 30+ языков (TS/JS, Python, Go, Rust,
Java, C#, PHP, Ruby, C/C++, Swift, Kotlin, Terraform и др.) и маршрутов
популярных веб-фреймворков.

Последний релиз на момент добавления в каталог — `v1.6.4` (2026-11-20), сами
мы его ещё не запускали. Автор анонсирует отдельную коммерческую hosted-платформу; эта
карточка — только про open-source CLI.

## Какую проблему решает

Агент восстанавливает структуру кода «вручную»: десятки вызовов grep/glob/Read,
по файлу за раз, прежде чем начать собственно задачу. Это тратит токены,
время и деньги, а динамические переходы (колбэки, интерфейс → реализация)
grep не находит.

**Заявления вендора (не наши измерения):** на 7 open-source репозиториях
(Claude Code headless, медиана 4 прогонов) — в среднем на 88% меньше вызовов
инструментов, на 62% меньше токенов, на 44% дешевле. Вендор сам указывает
обратную сторону: в длинных сессиях в контекстном окне остаётся примерно на 80%
больше «осевшего» контекста, т. к. ответы плотные и не вытесняются.
Выигрыш по стоимости сильно зависит от вопроса: от ~0% до 78%.

## Как используем

Пока не используем. **Гипотеза:** подключить к Claude Code / Cursor на средних
и крупных репозиториях для задач, где много «разведки»: онбординг в незнакомый
код, вопросы об архитектуре, оценка влияния изменений перед рефакторингом.

Границы (предполагаемые):

- на маленьких репозиториях выигрыш, по данным самого вендора, около нуля;
- в длинных сессиях следить за заполнением контекстного окна;
- телеметрия включена по умолчанию (анонимная, без кода и путей) — для
  рабочих машин отключать: `codegraph telemetry off` или `CODEGRAPH_TELEMETRY=0`;
- `.codegraph/` добавить в `.gitignore`.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-codegraph.md) | Пробовать CodeGraph | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Репозиторий: https://github.com/colbymchenry/codegraph
- Документация: https://colbymchenry.github.io/codegraph/
- npm: https://www.npmjs.com/package/@colbymchenry/codegraph
- Методика и результаты бенчмарка вендора — раздел «Benchmark Results» в README репозитория
- Остаточный контекст: https://github.com/colbymchenry/codegraph/blob/main/docs/benchmarks/residual-context-occupancy.md
- Телеметрия: https://github.com/colbymchenry/codegraph/blob/main/TELEMETRY.md
