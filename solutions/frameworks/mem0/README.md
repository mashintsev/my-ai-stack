---
title: Mem0
slug: mem0
category: frameworks
status: candidate
tags: [agent-memory, long-term-memory, personalization, rag, self-hosted]
homepage: https://docs.mem0.ai/
license: Apache-2.0 (OSS); commercial Platform
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Слой долговременной памяти агентов с извлечением фактов, поиском, library/self-hosted server и managed Platform.
---

# Mem0

## Что это

Memory layer для AI assistants и agents: сохраняет сведения на уровнях user, session и
agent, извлекает факты из взаимодействий и возвращает релевантные записи при поиске.
Доступен как Python/Node library, self-hosted server с API keys и dashboard либо managed
Platform. Открытая версия распространяется под Apache-2.0.

По умолчанию используются внешние LLM и embeddings; их нужно заменить или явно допустить
в политике данных. Публикованные benchmark-результаты Platform включают proprietary
оптимизации, поэтому не являются измерениями open-source версии или нашими результатами.

## Какую проблему решает

Добавляет персонализацию и преемственность между сессиями без самостоятельной реализации
извлечения, обновления и поиска воспоминаний. В отличие от чистой векторной БД, предоставляет
именно memory operations и жизненный цикл записей.

## Место в текущем стеке

Может использовать [Qdrant](../../tools/qdrant/) или
[PostgreSQL](../../tools/postgresql/) с pgvector как backend, но не заменяет источник
истины и транзакционное состояние. [LangMem](../langmem/) ближе для LangGraph-native
приложений, [Graphiti](../graphiti/) — для temporal graph, [Letta](../../agents/letta/)
объединяет память и agent runtime. [Hindsight](../hindsight/) добавляет синтез
выводов по сохранённой памяти.

## Как используем

Пока не используем. Гипотеза — отдельный self-hosted контур с синтетическими диалогами,
namespace на пользователя и явными проверками обновления, удаления и утечки между tenant.
Сравнивать качество ответа и стоимость LLM-вызовов с простым RAG baseline.
В разобранном Python OSS явное исправление выполняется через `update`. При удалении
по ID прежний текст остаётся в журнале. См. [продуктовый разбор Mem0](../../../docs/products/mem0.md).

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Mem0** | Library/self-hosted/managed; Apache-2.0 OSS | Быстрый старт, multi-level memory, выбор backends | Нужны LLM/embeddings; OSS и Platform не эквивалентны |
| LangMem | Embedded library; MIT | Hot-path/background primitives и LangGraph Store | Больше собственной схемы, хранения и эксплуатации |
| Graphiti | Self-hosted framework; Apache-2.0 | Temporal facts, provenance и graph retrieval | Требует graph DB и окружающего сервиса |
| Letta | Local/self-hosted runtime или Cloud; Apache-2.0 harness | Память встроена в stateful agent | Не просто memory layer; навязывает свой runtime |
| Zep | Managed/BYOC; commercial | Готовый governed context layer поверх графов | Внешняя зависимость и коммерческие условия |

## Публичные референсы

- [Обзор open-source версии и варианты запуска](https://docs.mem0.ai/open-source/overview).
- [Репозиторий, quickstart и интеграции](https://github.com/mem0ai/mem0).
- [Исследование архитектуры памяти Mem0](https://arxiv.org/abs/2504.19414).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные cookbooks и quickstart указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-mem0.md) | Пробовать Mem0 | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений и воспроизведения vendor benchmarks нет.

## Ссылки

- [Документация Mem0](https://docs.mem0.ai/).
- [Лицензия и исходный код](https://github.com/mem0ai/mem0).
