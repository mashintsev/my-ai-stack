---
title: Graphiti
slug: graphiti
category: frameworks
status: candidate
tags: [agent-memory, temporal-graph, knowledge-graph, provenance, neo4j]
homepage: https://github.com/getzep/graphiti
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый framework для temporal context graphs с историей фактов, provenance и гибридным поиском.
---

# Graphiti

## Что это

Python framework под Apache-2.0 для построения и запроса temporal context graphs.
Сохраняет entities, relationships и исходные episodes, назначает фактам интервалы
действия и поддерживает semantic, keyword и graph retrieval. Работает с Neo4j,
FalkorDB, Amazon Neptune и другими документированными backends.

Graphiti — библиотека, а не готовый production memory service. Приложение должно
обеспечить tenancy, доступ, ingestion и эксплуатацию. Поставляемые MCP/REST servers
являются reference implementations без authentication, authorization и защиты от
prompt injection; открывать их в недоверенную сеть нельзя.

## Какую проблему решает

Позволяет отвечать не только «что известно», но и «когда это было истинно» и «из какого
события получен факт». Подходит для изменяющихся связей и истории, где плоские chunks
или текущее значение в БД теряют происхождение и временной контекст.

## Место в текущем стеке

[Neo4j](../../tools/neo4j/) может быть graph backend, а
[LiteLLM](../litellm/) — инфраструктурой доступа к моделям при совместимой интеграции.
[Mem0](../mem0/) проще для фактов и персонализации, [LangMem](../langmem/) — для
LangGraph primitives. Zep использует Graphiti, но предоставляет отдельный managed/BYOC
context layer и не входит в эту карточку.

## Как используем

Пока не используем. Гипотеза — небольшой temporal graph решений и требований с episodes,
проверкой «текущее/историческое» состояния и provenance. Production-пилот строить на
`graphiti-core` в собственном сервисе, не на незащищённом reference server.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Graphiti** | Self-hosted library; Apache-2.0 | Temporal validity, episodes/provenance, hybrid graph search | Нужны graph DB, LLM, auth и operations; reference servers не production |
| Mem0 | Library/self-hosted/managed; Apache-2.0 OSS | Более простой memory API и персонализация | Меньше акцент на явный temporal graph |
| Zep | Managed/BYOC; commercial | Governance, users/threads, production retrieval и tools | Коммерческая внешняя платформа вместо библиотеки |
| LangMem | Embedded library; MIT | Гибкие memory tools и LangGraph integration | Temporal graph и provenance нужно проектировать самим |
| Neo4j + собственный слой | Self-hosted/Aura; GPL/Commercial | Полный контроль схемы и Cypher | Извлечение, инвалидация фактов и memory lifecycle собственные |

## Публичные референсы

- [Репозиторий, quickstart и ограничения reference servers](https://github.com/getzep/graphiti).
- [Сравнение Graphiti и Zep от разработчика](https://github.com/getzep/graphiti#graphiti-and-zep).
- [Статья о temporal knowledge graph architecture](https://arxiv.org/abs/2501.13956).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; quickstart демонстрирует episodes, индексы и поиск.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-graphiti.md) | Пробовать Graphiti | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений и воспроизведения публичных benchmarks нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/getzep/graphiti).
- [Официальное сравнение Graphiti и Zep](https://github.com/getzep/graphiti#zep-vs-graphiti).
