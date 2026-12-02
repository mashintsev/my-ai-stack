---
title: LangChain
slug: langchain
category: frameworks
status: candidate
tags: [agent-sdk, python, typescript, middleware]
homepage: https://docs.langchain.com/oss/python/langchain/overview
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph.
---

# LangChain

## Что это

Предоставляет готовый цикл агента через create_agent в Python и createAgent в JS. Middleware позволяет управлять контекстом и вызовами инструментов.

## Какую проблему решает

Позволяет добавить инструментальные вызовы и middleware к приложению, сохранив общий интерфейс для поддерживаемых моделей.

## Как используем

Гипотеза пилота. Проверить перенос простого агента с двумя инструментами между двумя модельными провайдерами. Проверить, как меняются типизированный результат и поведение при ошибке инструмента.

## Альтернативы

- [OpenAI Agents SDK](../../frameworks/openai-agents-sdk/README.md) — Цикл, handoffs и guardrails. Сверить нужную модель и инструменты.
- [Pydantic AI](../../frameworks/pydantic-ai/README.md) — Типизированные входы и результаты. Подходит для внедрения как шага Python-приложения.
- [LlamaIndex](../../frameworks/llamaindex/README.md) — Особенно близок в сценариях retrieval и RAG.
- [Haystack](../../frameworks/haystack/README.md) — Компонентные поисковые и RAG-пайплайны.
- [Google Agent Development Kit](../../frameworks/google-adk/README.md) — SDK с инструментами, агентными workflow и локальной диагностикой.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langchain.md) | Пробовать LangChain | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/oss/python/langchain/overview).
- [Лицензия и репозиторий Python](https://github.com/langchain-ai/langchain).
- [Документация JavaScript](https://docs.langchain.com/oss/javascript/langchain/overview).
