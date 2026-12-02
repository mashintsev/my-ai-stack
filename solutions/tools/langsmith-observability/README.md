---
title: LangSmith Observability
slug: langsmith-observability
category: tools
status: candidate
tags: [observability, traces, latency, opentelemetry]
homepage: https://docs.langchain.com/langsmith/observability
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Трассировка шагов агента, мониторинг задержек, ошибок и затрат в LangSmith.
---

# LangSmith Observability

## Что это

Собирает данные о запусках, обращениях к модели и инструментах. Трассы можно использовать для диагностики и отбора примеров в оценочные наборы.

## Какую проблему решает

Помогает увидеть, из какого вызова модели или инструмента возникли задержка, ошибка или затраты.

## Как используем

Гипотеза пилота. Сравнить наблюдаемость на одних и тех же синтетических трассах двух сервисов. Проверить сквозную идентификацию запроса, фильтры и удаление чувствительных атрибутов до экспорта.

## Альтернативы

- [Langfuse](../../tools/langfuse/README.md) — Самостоятельное размещение или облако, инструментация OpenTelemetry.
- [Arize Phoenix](../../tools/phoenix/README.md) — OpenTelemetry-трассы, разбор вызовов и оценки.
- [Datadog Agent Observability](../../tools/datadog-agent-observability/README.md) — Связь трасс агента с APM и мониторингом приложения.
- [Braintrust](../../tools/braintrust/README.md) — Трассировка и поиск проблем, связанных с качеством результатов.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-observability.md) | Пробовать LangSmith Observability | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/observability).
