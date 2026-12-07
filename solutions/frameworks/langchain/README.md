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

LangChain предоставляет настраиваемый агентный SDK через `create_agent` в Python и `createAgent` в JS. Общий интерфейс связывает модель, инструменты, инструкции и middleware. SDK построен поверх LangGraph; механизм состояния, прерываний и сохранения исполнения зависит от конфигурации. LangSmith — отдельная, необязательная платформа наблюдаемости и оценки.

По данным официальных пакетов PyPI на 2026-12-07 опубликованы [langchain 1.5.2](https://pypi.org/project/langchain/1.5.2/) и [langchain-core 1.9.2](https://pypi.org/project/langchain-core/1.9.2/). Это разные пакеты, версии не означают собственных испытаний.

### Положение в экосистеме

- [LangGraph](../../orchestration/langgraph/README.md) — низкоуровневая оркестрация со связанным состоянием.
- [Deep Agents](../deepagents/README.md) — более высокоуровневый harness поверх LangChain.
- [Managed Deep Agents](../../orchestration/managed-deep-agents/README.md) — управляемое предложение для размещения.
- [LangSmith](../../tools/langsmith/README.md) — отдельная платформа оценки, наблюдаемости, размещения и управления.

Документация разграничивает эти уровни. При выборе только SDK не требуется автоматически приобретать или подключать весь стек LangSmith.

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

- [Общая документация экосистемы](https://docs.langchain.com/).
- [Документация Python SDK](https://docs.langchain.com/oss/python/langchain/overview).
- [Лицензия и репозиторий Python](https://github.com/langchain-ai/langchain).
- [Документация JavaScript](https://docs.langchain.com/oss/javascript/langchain/overview).
