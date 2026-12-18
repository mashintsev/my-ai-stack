---
title: Context Mode
slug: context-mode
category: tools
status: evaluating
tags: [context-management, token-optimization, mcp, hooks, codex, claude-code]
homepage: https://contextmode.ai/
license: Elastic-2.0
version_tested: "2.2.14"
added: 2026-12-12
review_by: 2027-01-14
summary: Локальный MCP-плагин, который индексирует объёмный вывод инструментов и возвращает агенту нужные фрагменты.
---
# Context Mode

## Что это

Бесплатный локальный плагин для Codex, Claude Code и других агентов разработки.
Обрабатывает объёмные результаты инструментов локально и индексирует длинный
вывод в SQLite FTS5. Агент получает краткий результат и может запросить
нужные фрагменты через поиск. Исходный код доступен по Elastic License 2.0.
[Архитектура](https://github.com/mksglu/context-mode/blob/main/docs/how-it-works.md),
[лицензия версии 2.2.14](https://github.com/mksglu/context-mode/blob/v2.2.14/LICENSE).

## Какую проблему решает

Логи сборок и тестов занимают место в контексте агента, хотя для следующего
шага часто достаточно нескольких строк. После краткого ответа агент может
найти в индексе соседние строки или другую ошибку без повторного запуска
команды. [Как устроены индексация и поиск](https://github.com/mksglu/context-mode/blob/main/docs/how-it-works.md).

## Как используем

В рабочей сессии через `ctx_execute` получили сводку статусов из карточек каталога.

CLI сообщил версию 2.2.14, а подключённый MCP-инструмент
`ctx_execute` выполнил простой тестовый вызов. Данных об эффекте на рабочих
задачах пока нет.

Гипотеза для пилота — направлять объёмные логи сборок и тестов через
`ctx_batch` или `ctx_execute`, затем уточнять детали через `ctx_search`.
Базовый режим для сравнения — [RTK](../rtk/). В пилоте рассматриваем локальный
плагин. У Context Mode Gateway отдельная подписка и обработка запросов
на сервере сервиса. [Описание плагина и Gateway](https://github.com/mksglu/context-mode#context-mode-gateway).

## Адаптация

См. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-context-mode.md) | Проверить Context Mode на диагностике объёмных логов | superseded |
| [0002](adr/0002-pilot.md) | Начать пилот Context Mode для анализа вывода команд | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий Context Mode](https://github.com/mksglu/context-mode)
- [Установка и поддерживаемые агенты](https://github.com/mksglu/context-mode/blob/main/docs/install/README.md)
- [Безопасность и приватность](https://github.com/mksglu/context-mode#security-and-privacy)
- [Релиз 2.2.14](https://github.com/mksglu/context-mode/releases/tag/v2.2.14)
