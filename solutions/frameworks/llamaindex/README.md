---
title: LlamaIndex
slug: llamaindex
category: frameworks
status: candidate
tags: [rag, retrieval, workflows, agent-sdk]
homepage: https://github.com/run-llama/llama_index
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Фреймворк для индексации данных, retrieval, RAG и агентов с пошаговыми workflows.
---

# LlamaIndex

## Что это

Предоставляет компоненты загрузки, преобразования и поиска документов. Поверх них можно строить запросы и агентные workflows.

## Какую проблему решает

Даёт готовые компоненты для поиска по документам и связывания ответов с источниками.

## Как используем

Гипотеза пилота. Собрать retrieval по одной тестовой коллекции с воспроизводимыми источниками и сравнить ответ и ссылки с Haystack.

## Альтернативы

- [LangChain](../../frameworks/langchain/README.md) — SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph.
- [Haystack](../../frameworks/haystack/README.md) — Python-фреймворк для компонентных RAG-пайплайнов, поиска и агентов.
- [Pydantic AI](../../frameworks/pydantic-ai/README.md) — Python-фреймворк агентов с типизированными результатами, зависимостями и инструментами.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-llamaindex.md) | Пробовать LlamaIndex | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/run-llama/llama_index).
