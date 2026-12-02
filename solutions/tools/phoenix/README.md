---
title: Arize Phoenix
slug: phoenix
category: tools
status: candidate
tags: [observability, evals, opentelemetry, playground]
homepage: https://github.com/Arize-ai/phoenix
license: ELv2
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Наблюдаемость и оценка LLM-приложений с OpenTelemetry, датасетами и экспериментами.
---

# Arize Phoenix

## Что это

Принимает инструментированные трассы и позволяет запускать эксперименты и разбирать результаты. Prompt Playground покрывает интерактивную проверку промптов и вызовов модели.

## Какую проблему решает

Позволяет исследовать причины неудачных ответов, переходя от оценок к конкретным spans.

## Как используем

Гипотеза пилота. Импортировать трассы двух версий и проверить связь между примером датасета, оценкой и вызовом инструмента.

## Альтернативы

- [Langfuse](../../tools/langfuse/README.md) — Платформа с трассировкой, оценками, управлением промптами и AI Gateway.
- [LangSmith Observability](../../tools/langsmith-observability/README.md) — Трассировка шагов агента, мониторинг задержек, ошибок и затрат в LangSmith.
- [Braintrust](../../tools/braintrust/README.md) — Платформа трассировки и оценки с ассистентом Loop для исследования проблем и подготовки evals.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-phoenix.md) | Пробовать Arize Phoenix | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/Arize-ai/phoenix).
- [Лицензия](https://github.com/Arize-ai/phoenix/blob/main/LICENSE).
