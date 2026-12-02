---
title: Neo4j
slug: neo4j
category: tools
status: candidate
tags: [graph-database, knowledge-graph, context-engineering, idp, aipdlc]
homepage: https://neo4j.com/
license: GPL-3.0 (Community), Commercial (Enterprise)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Графовая СУБД для связей между спецификациями, артефактами, политиками и результатами PDLC.
---

# Neo4j

## Что это

Графовая СУБД, хранящая узлы, направленные типизированные связи и свойства.
Запросы выполняются на языке Cypher. Community Edition распространяется по GPLv3,
Enterprise — по коммерческой лицензии.

## Какую проблему решает

В PDLC важны не только документы, но и связи «требование → изменение → тест →
доказательство → решение». Реляционное хранилище может представить их, но граф
упрощает обход зависимостей и оценку влияния изменений.

## Рекомендация whitepaper

Раздел 4.1, с. 72, указывает «Neo4j или аналог» как граф знаний для
структурированных отношений между артефактами PDLC. Документ допускает замену и не
приводит сравнительных измерений конкретных СУБД.

## Как используем

Пока не используем. Возможный пилот — небольшой граф происхождения артефактов с
проверкой запросов impact analysis. До него сравнить с PostgreSQL: граф нужен
только при подтверждённом преимуществе на реальных запросах.

## Связь с agent memory

[Graphiti](../../frameworks/graphiti/) использует Neo4j как документированный backend
для temporal context graph и добавляет episodes, интервалы действительности фактов и
hybrid retrieval. Neo4j сам по себе не реализует extraction и memory lifecycle; reference
servers Graphiti не следует выставлять без собственных auth и isolation.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Neo4j** | Self-hosted / Aura; GPLv3 Community, commercial Enterprise | Зрелый property graph и Cypher | Enterprise-функции платные, отдельная СУБД |
| Memgraph | Self-hosted / managed; BSL и commercial | Cypher-совместимость и акцент на in-memory аналитику | Меньше экосистема |
| NebulaGraph | Self-hosted / managed; Apache-2.0 core | Распределённое масштабирование графа | Другой диалект запросов и эксплуатационная сложность |
| Apache AGE + PostgreSQL | Self-hosted; Apache-2.0 | Графовые запросы рядом с реляционными данными | Меньше специализированных графовых возможностей |

## Публичные референсы

- [Основы графовой модели](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/).
- [Руководство по началу работы](https://neo4j.com/docs/getting-started/).
- [Официальные условия лицензирования](https://neo4j.com/licensing/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-neo4j.md) | Пробовать Neo4j | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.1, с. 72](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Документация Neo4j](https://neo4j.com/docs/).
