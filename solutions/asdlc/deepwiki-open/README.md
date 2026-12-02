---
title: DeepWiki-Open
slug: deepwiki-open
category: asdlc
status: candidate
tags: [codebase, documentation, wiki, retrieval]
homepage: https://github.com/AsyncFuncAI/deepwiki-open
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Самостоятельно разворачиваемый генератор вики для Git-репозиториев с диаграммами и вопросами к коду.
---

# DeepWiki-Open

## Что это

Независимый проект под MIT, также обозначенный в репозитории как Grok-Wiki.
Создаёт веб-вики с диаграммами и картой кода по репозиториям GitHub, GitLab
и Bitbucket. Вопросы к коду обрабатываются через поиск по репозиторию
и выбранную модель. [Репозиторий](https://github.com/AsyncFuncAI/deepwiki-open),
[описание backend](https://github.com/AsyncFuncAI/deepwiki-open/blob/main/api/README.md).

Есть конфигурации Docker Compose и Helm chart. Для сценария с локальной
моделью проект документирует Ollama. При размещении нужно отдельно настроить
генерацию, embeddings и хранение кэша: Helm chart сохраняет данные
`~/.adalflow` на постоянном томе.
[Ollama](https://github.com/AsyncFuncAI/deepwiki-open/blob/main/Ollama-instruction.md),
[Helm chart](https://github.com/AsyncFuncAI/deepwiki-open/tree/main/charts/deepwiki-open).

## Какую проблему решает

Создаёт обзор архитектуры и интерфейс вопросов к репозиторию для команды, которая размещает сервис сама.

## Как используем

Гипотеза пилота — поднять сервис для синтетического репозитория с локальной
генерацией и embeddings. Изменить код и проверить, что после документированного
обновления или пересборки карта модулей и ответы соответствуют новой ревизии.

## Альтернативы

- [DeepWiki](../deepwiki/) — размещённая у Cognition веб-вики и MCP для публичных репозиториев.
- [OpenWiki](../openwiki/) — Markdown-вики в Git с обновлением из CLI или CI.
- [Git](../../tools/git/) — ручное ведение Markdown и проверяемая история изменений.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-deepwiki-open.md) | Пробовать DeepWiki-Open | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/AsyncFuncAI/deepwiki-open/blob/main/LICENSE).
