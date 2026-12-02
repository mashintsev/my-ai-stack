---
title: OpenAI Agents SDK
slug: openai-agents-sdk
category: frameworks
status: candidate
tags: [agent-sdk, handoffs, guardrails, tracing]
homepage: https://github.com/openai/openai-agents-python
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: SDK для циклов агентов, инструментов, передачи задач между агентами и трассировки.
---

# OpenAI Agents SDK

## Что это

Python SDK предоставляет Runner, handoffs, инструменты и guardrails. Приложение задаёт режим запуска и хранение состояния. Для JavaScript есть отдельный пакет.

## Какую проблему решает

Делает последовательность инструментальных вызовов и передачу задач между агентами доступной через компактный SDK.

## Как используем

Гипотеза пилота. На синтетических запросах проверить типизированный результат, передачу задачи и прерывание при нарушении правила.

## Альтернативы

- [LangChain](../../frameworks/langchain/README.md) — SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph.
- [Pydantic AI](../../frameworks/pydantic-ai/README.md) — Python-фреймворк агентов с типизированными результатами, зависимостями и инструментами.
- [Deep Agents](../../frameworks/deepagents/README.md) — MIT agent harness поверх LangGraph с persistence, subagents, filesystem, context management и skills.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openai-agents-sdk.md) | Пробовать OpenAI Agents SDK | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/openai/openai-agents-python).
