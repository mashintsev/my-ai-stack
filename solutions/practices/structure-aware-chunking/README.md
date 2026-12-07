---
title: Structure-aware chunking for RAG
slug: structure-aware-chunking
category: practices
status: candidate
tags: [rag, chunking, provenance, retrieval]
homepage: https://pragmatic-km-guide.ru/practices/ai-km/ontology-graph-rag.html
license: "Практика; источник CC BY-SA 4.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Разбиение документов для RAG с сохранением структурных границ, заголовков и происхождения фрагментов.
---

# Structure-aware chunking for RAG

## Что это

Границы чанков определяются разделами, таблицами, абзацами или синтаксисом, затем поддерживается связь с документом, версией и местом в источнике. Контекстное обогащение не гарантирует правильность ответа; сравнивать на разных типах документов.

## Какую проблему решает

Фиксированная длина чанка может разорвать определение и условия применимости, ухудшая поиск и цитирование.

## Как используем

Гипотеза пилота. Подготовить одинаковый корпус Markdown, таблиц и API-описаний, сравнить разбиение фиксированной длины с структурным, сохраняя один embedder и модель. Собственных результатов нет.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-structure-aware-chunking.md) | Пробовать Structure-aware chunking for RAG | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Первоисточник](https://pragmatic-km-guide.ru/practices/ai-km/ontology-graph-rag.html).
- [Разбор Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
- [Azure Architecture Center: RAG chunking](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-chunking-phase).
- [Azure Architecture Center: chunk enrichment](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-enrichment-phase).
