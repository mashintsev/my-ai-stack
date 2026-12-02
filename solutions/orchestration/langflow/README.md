---
title: Langflow
slug: langflow
category: orchestration
status: candidate
tags: [low-code, visual-builder, rag, workflows]
homepage: https://docs.langflow.org/
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Визуальная среда сборки и запуска AI-процессов с компонентами и собственными расширениями.
---

# Langflow

## Что это

Разработчик связывает узлы моделей, инструментов и обработки данных, тестирует поток через Playground и может вызывать его через API.

## Какую проблему решает

Облегчает прототипирование и интерактивную проверку отдельных узлов в одном потоке.

## Как используем

Гипотеза пилота. Собрать и экспортировать поток на синтетических данных, затем заменить один компонент и сравнить полученный результат.

## Альтернативы

- [Dify](../../orchestration/dify/README.md) — Визуальная платформа для сборки и публикации LLM-приложений, агентов и RAG-процессов.
- [LangSmith Fleet](../../orchestration/langsmith-fleet/README.md) — Конструктор и среда запуска агентов без кода с шаблонами, подключениями и расписаниями.
- [n8n](../../orchestration/n8n/README.md) — Fair-code платформа визальных workflows и интеграций с self-hosted Community и коммерческими редакциями.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langflow.md) | Пробовать Langflow | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langflow.org/).
