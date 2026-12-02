---
title: LangSmith Engine
slug: langsmith-engine
category: asdlc
status: candidate
tags: [agent-improvement, trace-analysis, evals, pull-request]
homepage: https://docs.langchain.com/langsmith/engine
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Агент анализа трасс, который группирует проблемы и предлагает исправления и наборы проверок.
---

# LangSmith Engine

## Что это

Engine использует существующие трассы LangSmith, формирует проблемы и может предлагать изменения промптов, проверки и PR с исправлениями. Доступ к данным и коду описан отдельно.

## Какую проблему решает

Уменьшает ручной разбор повторяющихся сбоев и превращает наблюдение в проверяемую гипотезу для исправления.

## Как используем

Гипотеза пилота. Подать трассы с известными повторяющимися сбоями. Проверить достоверность группировки, наличие ссылок на исходные трассы и воспроизводимость предложенных проверок.

## Альтернативы

- [Braintrust](../../tools/braintrust/README.md) — Loop исследует трассы и помогает формировать evals. Проверить покрытие сценариев исправления.
- [Datadog Agent Observability](../../tools/datadog-agent-observability/README.md) — Patterns помогает выделить типовые сбои. Для правок в репозитории потребуется отдельный процесс.
- [Langfuse](../../tools/langfuse/README.md) — Трассы и эксперименты как основа ручного цикла улучшения.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-engine.md) | Пробовать LangSmith Engine | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/engine).
- [Обработка данных и доступ к репозиториям](https://docs.langchain.com/langsmith/engine-security).
