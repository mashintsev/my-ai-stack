---
title: Langfuse
slug: langfuse
category: tools
status: candidate
tags: [observability, evals, llm-gateway, opentelemetry]
homepage: https://github.com/langfuse/langfuse
license: MIT core + commercial enterprise terms
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Платформа с трассировкой, оценками, управлением промптами и AI Gateway.
---

# Langfuse

## Что это

Документированы самостоятельное размещение и облако, OpenTelemetry-инструментация, датасеты и управление промптами. У Enterprise-кода отдельная лицензия.

## Какую проблему решает

Собирает в одном месте диагностику вызовов, управление промптами и регрессионные проверки.

## Как используем

Гипотеза пилота. Экспортировать одинаковые синтетические трассы и воспроизвести регрессионный набор для двух версий агента.

## Альтернативы

- [LangSmith](../../tools/langsmith/README.md) — Платформа LangChain для трассировки, оценки, развёртывания и управления агентами.
- [Arize Phoenix](../../tools/phoenix/README.md) — Наблюдаемость и оценка LLM-приложений с OpenTelemetry, датасетами и экспериментами.
- [Braintrust](../../tools/braintrust/README.md) — Платформа трассировки и оценки с ассистентом Loop для исследования проблем и подготовки evals.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langfuse.md) | Пробовать Langfuse | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/langfuse/langfuse).
- [Разделение лицензий](https://github.com/langfuse/langfuse/blob/main/LICENSE).
