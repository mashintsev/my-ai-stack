---
title: Datadog Agent Observability
slug: datadog-agent-observability
category: tools
status: candidate
tags: [observability, evals, apm, patterns]
homepage: https://docs.datadoghq.com/llm_observability/
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Наблюдаемость агентов в Datadog с трассами, оценками и диагностикой в контексте APM.
---

# Datadog Agent Observability

## Что это

Позволяет исследовать задержки и ошибки, настраивать оценки и использовать Patterns для выделения повторяющегося поведения. Подходит, когда трассы агента нужно связать с метриками приложения.

## Какую проблему решает

Позволяет расследовать агентную ошибку вместе с задержкой запроса и состоянием остальных сервисов.

## Как используем

Гипотеза пилота. Проверить корреляцию агентной трассы с APM и обнаружение заранее внесённого повторяющегося сбоя.

## Альтернативы

- [LangSmith Observability](../../tools/langsmith-observability/README.md) — Трассировка шагов агента, мониторинг задержек, ошибок и затрат в LangSmith.
- [Braintrust](../../tools/braintrust/README.md) — Платформа трассировки и оценки с ассистентом Loop для исследования проблем и подготовки evals.
- [Langfuse](../../tools/langfuse/README.md) — Платформа с трассировкой, оценками, управлением промптами и AI Gateway.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-datadog-agent-observability.md) | Пробовать Datadog Agent Observability | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.datadoghq.com/llm_observability/).
