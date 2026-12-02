---
title: Braintrust
slug: braintrust
category: tools
status: candidate
tags: [evals, observability, datasets, agent-improvement]
homepage: https://www.braintrust.dev/
license: Commercial platform
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Платформа трассировки и оценки с ассистентом Loop для исследования проблем и подготовки evals.
---

# Braintrust

## Что это

Позволяет регистрировать прогоны, сравнивать эксперименты на датасетах и анализировать повторяющиеся ошибки. Loop помогает исследовать трассы и создавать проверки.

## Какую проблему решает

Помогает превратить повторяющиеся проблемы из рабочих трасс в оценки, которые можно запускать для каждой версии.

## Как используем

Гипотеза пилота. Проверить, выделяет ли Loop заранее известную группу ошибок и можно ли из неё получить проверку регрессии на отдельном наборе.

## Альтернативы

- [LangSmith Engine](../../asdlc/langsmith-engine/README.md) — Агент анализа трасс, который группирует проблемы и предлагает исправления и наборы проверок.
- [Langfuse](../../tools/langfuse/README.md) — Платформа с трассировкой, оценками, управлением промптами и AI Gateway.
- [Arize Phoenix](../../tools/phoenix/README.md) — Наблюдаемость и оценка LLM-приложений с OpenTelemetry, датасетами и экспериментами.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-braintrust.md) | Пробовать Braintrust | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://www.braintrust.dev/).
