---
title: Haystack
slug: haystack
category: frameworks
status: candidate
tags: [rag, pipelines, retrieval, agent-sdk]
homepage: https://github.com/deepset-ai/haystack
license: Apache-2.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Python-фреймворк для компонентных RAG-пайплайнов, поиска и агентов.
---

# Haystack

## Что это

Пайплайн связывает retrievers, генераторы и пользовательские компоненты. Агентный компонент позволяет вызывать инструменты и использовать модельный цикл.

## Какую проблему решает

Позволяет сравнивать способы индексации и retrieval, заменяя отдельные компоненты пайплайна.

## Как используем

Гипотеза пилота. Сравнить два варианта поиска на фиксированной коллекции и проверить замену retriever без изменения интерфейса ответа.

## Альтернативы

- [LlamaIndex](../../frameworks/llamaindex/README.md) — Фреймворк для индексации данных, retrieval, RAG и агентов с пошаговыми workflows.
- [LangChain](../../frameworks/langchain/README.md) — SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph.
- [Dify](../../orchestration/dify/README.md) — Визуальная платформа для сборки и публикации LLM-приложений, агентов и RAG-процессов.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-haystack.md) | Пробовать Haystack | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/deepset-ai/haystack).
