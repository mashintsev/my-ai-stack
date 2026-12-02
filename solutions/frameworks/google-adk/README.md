---
title: Google Agent Development Kit
slug: google-adk
category: frameworks
status: candidate
tags: [agent-sdk, workflows, multi-agent, debugging]
homepage: https://github.com/google/adk-python
license: Apache-2.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: SDK Google для агентов, workflow и локальной отладки взаимодействий.
---

# Google Agent Development Kit

## Что это

Поддерживает tool-using агентов и компоненты управления потоком. Веб-интерфейс ADK доступен для локальной разработки, продакшен-размещение выбирается отдельно.

## Какую проблему решает

Помогает описать маршруты работы нескольких агентов в коде и проверить их локально.

## Как используем

Гипотеза пилота. Воспроизвести многошаговый маршрут и проследить состояние после сбоя шага в локальном интерфейсе отладки.

## Альтернативы

- [LangChain](../../frameworks/langchain/README.md) — SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph.
- [LangGraph](../../orchestration/langgraph/README.md) — Низкоуровневый runtime stateful agent graphs с persistence, streaming, human-in-the-loop и явным control flow.
- [OpenAI Agents SDK](../../frameworks/openai-agents-sdk/README.md) — SDK для циклов агентов, инструментов, передачи задач между агентами и трассировки.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-google-adk.md) | Пробовать Google Agent Development Kit | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/google/adk-python).
