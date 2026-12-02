---
title: Qdrant
slug: qdrant
category: tools
status: candidate
tags: [vector-database, semantic-search, rag, context-engineering, aipdlc]
homepage: https://qdrant.tech/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Векторная СУБД для семантического и гибридного поиска по спецификациям и паттернам.
---

# Qdrant

## Что это

Open-source векторная СУБД с HTTP/gRPC API, фильтрацией по payload, dense,
sparse и hybrid retrieval. Доступны self-hosted, managed, hybrid и private cloud
варианты.

## Какую проблему решает

Поиск по точным словам не находит спецификации и паттерны с близким смыслом, но
другой терминологией. Qdrant возвращает семантически релевантный контекст для RAG
и агентных сессий, а фильтры ограничивают область выдачи.

## Рекомендация whitepaper

Раздел 4.1, с. 72, предлагает Qdrant/Weaviate как векторное хранилище для
семантического поиска по спецификациям и паттернам. Выбор между ними не закреплён.

## Как используем

Пока не используем. Возможный пилот — сравнить Qdrant и Weaviate на одном наборе
запросов с измерением recall, задержки и качества фильтрации. Сам факт использования
векторной БД не доказывает качество ответов агента.

## Связь с agent memory

Qdrant выполняет retrieval, но не решает, какие факты сохранить, обновить или забыть.
[Mem0](../../frameworks/mem0/) использует локальный Qdrant как OSS default vector store;
поверх него всё равно нужны проверки качества памяти, tenant isolation и retention.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Qdrant** | Self-hosted / managed; Apache-2.0 core | Гибридный поиск, фильтры, варианты private deployment | HA и управление зависят от редакции |
| Weaviate | Self-hosted / managed; BSD-3-Clause core | Объекты и векторы, RAG и модельные интеграции | Часть enterprise-функций отдельно лицензируется |
| Milvus | Self-hosted / managed; Apache-2.0 | Масштабирование крупных векторных коллекций | Более тяжёлая распределённая архитектура |
| pgvector | PostgreSQL extension; PostgreSQL License | Векторы рядом с транзакционными данными | Меньше специализированных механизмов масштабирования |

## Публичные референсы

- [Обзор архитектуры и развёртывания](https://qdrant.tech/documentation/overview/).
- [Официальный quickstart](https://qdrant.tech/documentation/quickstart/).
- [Репозиторий и лицензия](https://github.com/qdrant/qdrant).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичный quickstart указан выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-qdrant.md) | Пробовать Qdrant | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.1, с. 72](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Документация Qdrant](https://qdrant.tech/documentation/).
