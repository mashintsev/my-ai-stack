---
title: LangSmith Studio
slug: langsmith-studio
category: tools
status: candidate
tags: [agent-debugging, graph, playground, langsmith]
homepage: https://docs.langchain.com/langsmith/studio
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Среда интерактивного запуска и отладки агентов через протокол Agent Server.
---

# LangSmith Studio

## Что это

Показывает архитектуру графа, позволяет запускать агента, работать с threads и запускать эксперименты. Для совместимых LangGraph-графов документирована отладка через time travel.

## Какую проблему решает

Помогает локализовать сбой по шагам графа и повторить диагностический прогон на том же агенте.

## Как используем

Гипотеза пилота. Воспроизвести сбой тестового графа, изучить состояние перед ветвлением и перепроверить исправление на наборе задач.

## Альтернативы

- [Google Agent Development Kit](../../frameworks/google-adk/README.md) — Локальный интерфейс ADK для просмотра событий и отладки своих агентов.
- [Langflow](../../orchestration/langflow/README.md) — Визуальное построение и интерактивные прогоны в Playground.
- [Arize Phoenix](../../tools/phoenix/README.md) — Частичное пересечение в Prompt Playground и разборе трасс.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-studio.md) | Пробовать LangSmith Studio | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/studio).
