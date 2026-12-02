---
title: LangSmith Evaluation
slug: langsmith-evaluation
category: asdlc
status: candidate
tags: [evals, datasets, regression, prompts]
homepage: https://docs.langchain.com/langsmith/evaluation
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Наборы данных, оценщики и эксперименты для сравнения версий агента и анализа рабочих запусков.
---

# LangSmith Evaluation

## Что это

Offline-оценка сравнивает версии на заранее подготовленных примерах. Online-оценка использует отобранные рабочие запуски. Промпты и инструменты Studio помогают воспроизводить эксперименты.

## Какую проблему решает

Позволяет проверять изменения модели и промптов на общей выборке до выпуска и наблюдать качество после него.

## Как используем

Гипотеза пилота. Подготовить версионируемый синтетический набор и проверить, что оценщик выявляет заранее внесённые регрессии, включая ошибочные вызовы инструментов.

## Альтернативы

- [Braintrust](../../tools/braintrust/README.md) — Датасеты, эксперименты и автоматическая оценка.
- [promptfoo](../../asdlc/promptfoo/README.md) — Тесты промптов и моделей из конфигурации в CI.
- [Arize Phoenix](../../tools/phoenix/README.md) — Эксперименты, датасеты и оценка трасс.
- [Langfuse](../../tools/langfuse/README.md) — Наборы тестов, оценки и управление промптами.
- [Inspect AI](../../asdlc/inspect-ai/README.md) — Программируемые оценки и воспроизводимое исполнение задач.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-evaluation.md) | Пробовать LangSmith Evaluation | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/evaluation).
