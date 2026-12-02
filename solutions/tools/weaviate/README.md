---
title: Weaviate
slug: weaviate
category: tools
status: candidate
tags: [vector-database, semantic-search, rag, context-engineering, aipdlc]
homepage: https://weaviate.io/
license: BSD-3-Clause (core), Commercial (enterprise)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Векторная СУБД для хранения объектов и embeddings, семантического поиска и RAG.
---

# Weaviate

## Что это

Векторная СУБД, хранящая объекты вместе с embeddings и поддерживающая semantic и
hybrid search, RAG и агентные рабочие процессы. Доступны open-source ядро,
self-hosted и Weaviate Cloud. Код вне каталога `wl` лицензируется BSD-3-Clause;
enterprise-код имеет отдельную лицензию.

## Какую проблему решает

Агенту нужен управляемый поиск контекста по смыслу, а не передача всей базы
знаний в prompt. Weaviate объединяет данные, векторный индекс и модельные
интеграции.

## Рекомендация whitepaper

Раздел 4.1, с. 72, предлагает Qdrant/Weaviate для семантического поиска по
спецификациям и паттернам. Документ не отдаёт предпочтение одному решению.

## Как используем

Пока не используем. Возможный пилот — единый набор документов и золотых запросов
для сравнения с Qdrant по качеству retrieval, задержке и стоимости эксплуатации.

## Связь с agent memory

Weaviate может обслуживать семантический retrieval для памяти, однако extraction,
consolidation, temporal updates и deletion остаются отдельным слоем. Для этого слоя
сравнить [Mem0](../../frameworks/mem0/), [LangMem](../../frameworks/langmem/) и
[Graphiti](../../frameworks/graphiti/) по модели памяти, а не только по backend.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Weaviate** | Self-hosted / managed; BSD-3-Clause core | Объектная модель, гибридный поиск, AI-интеграции | Enterprise-функции и managed-сервисы отдельно |
| Qdrant | Self-hosted / managed; Apache-2.0 core | Фильтрация и hybrid retrieval, простой API | Требует отдельного выбора inference-контура |
| Milvus | Self-hosted / managed; Apache-2.0 | Крупные распределённые векторные нагрузки | Больше инфраструктурных компонентов |
| pgvector | PostgreSQL extension; PostgreSQL License | Минимум новых сервисов при существующем PostgreSQL | Не всегда подходит для специализированного retrieval |

## Публичные референсы

- [Официальное введение и варианты развёртывания](https://docs.weaviate.io/weaviate).
- [Quickstart](https://docs.weaviate.io/weaviate/quickstart).
- [Структура лицензий исходного кода](https://github.com/weaviate/weaviate/blob/main/LICENSE).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичный quickstart указан выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-weaviate.md) | Пробовать Weaviate | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.1, с. 72](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Документация Weaviate](https://docs.weaviate.io/).
