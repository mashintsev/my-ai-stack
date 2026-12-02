---
title: LangMem
slug: langmem
category: frameworks
status: candidate
tags: [agent-memory, long-term-memory, langgraph, memory-extraction, open-source]
homepage: https://langchain-ai.github.io/langmem/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: MIT-библиотека memory primitives для hot-path и background извлечения, поиска и консолидации памяти агентов.
---

# LangMem

## Что это

Библиотека LangChain под MIT для извлечения сведений из диалогов, оптимизации поведения
и долговременной памяти. Предоставляет core API, memory tools в hot path и background
memory manager. Может работать с разными хранилищами, а LangGraph Store поддерживается
нативно.

`InMemoryStore` из quickstart теряет данные после перезапуска и подходит только для
эксперимента. Production-сценарий требует постоянного backend, например документированного
Postgres Store, а также собственных правил namespace, удаления и контроля качества.

## Какую проблему решает

Даёт разработчику отдельные строительные блоки памяти вместо готового black-box сервиса:
агент может записывать и искать сведения во время диалога, а фоновый процесс — извлекать,
объединять и обновлять знания.

## Место в текущем стеке

Естественное дополнение [LangGraph](../../orchestration/langgraph/) и
[PostgreSQL](../../tools/postgresql/). [Mem0](../mem0/) предлагает более готовый memory
service, [Graphiti](../graphiti/) — temporal graph, [Letta](../../agents/letta/) — целый
stateful runtime. LangMem не заменяет checkpointing краткосрочного состояния LangGraph.

## Как используем

Пока не используем. Гипотеза — LangGraph agent с persistent Postgres Store, отдельными
namespace пользователей и background consolidation. Проверить ошибочные воспоминания,
обновление противоречий, удаление и дополнительные LLM-вызовы на синтетическом наборе.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **LangMem** | Embedded library; MIT | Гибкие primitives, hot path/background, LangGraph Store | Схема, persistence, deletion и operations на приложении |
| Mem0 | Library/server/managed; Apache-2.0 OSS | Готовый memory API, server и dashboard | Меньше контроля над внутренним pipeline; Platform отличается |
| Graphiti | Self-hosted library; Apache-2.0 | Temporal facts, graph traversal и provenance | Требует graph DB и более сложной эксплуатации |
| Letta | Self-hosted runtime/Cloud; Apache-2.0 | Память и harness в одном продукте | Нельзя взять только лёгкую библиотеку памяти |
| Собственный Store + prompts | Любой backend и собственный код | Минимум зависимостей и полный контроль | Нужно реализовать consolidation, updates и evals |

## Публичные референсы

- [Официальная документация и quickstart](https://langchain-ai.github.io/langmem/).
- [Репозиторий и примеры](https://github.com/langchain-ai/langmem).
- [Документация LangGraph по долговременной памяти](https://docs.langchain.com/oss/python/langgraph/memory).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные hot-path и background quickstarts указаны в документации.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langmem.md) | Пробовать LangMem | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код и лицензия](https://github.com/langchain-ai/langmem).
- [API reference](https://langchain-ai.github.io/langmem/reference/).
