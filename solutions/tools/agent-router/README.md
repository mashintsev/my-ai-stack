---
title: Agent Router
slug: agent-router
category: tools
status: candidate
tags: [model-selection, cost-control, coding-agent, advisory, experimental]
homepage: https://github.com/FlorianBruniaux/agent-router
license: Apache-2.0
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Экспериментальная локальная CLI для объяснимого подбора модели и уровня reasoning effort для инженерных задач.
---

# Agent Router

## Что это

Agent Router описывает рекомендательную классификацию и выбор модели и effort по заданному контексту и ограничениям. README маркирует экспериментальную зрелость, широкая эффективность не доказана; в Cargo.toml main версия 0.0.1. В каталог включён только консультативный сценарий, не исполнительный контур.

## Какую проблему решает

Выбор модели обычно повторяется вручную, а цена запроса не показывает стоимость полезного результата.

## Как используем

Пока не испытывали. Гипотеза: Сравнить рекомендации с экспертными решениями на синтетических обычных задачах; не давать доступа к исполнению, не изменять права и не подключать рабочую среду. Собственных результатов нет.

## Альтернативы

[Экономика агентных задач](../../practices/agent-unit-economics/README.md) — методика оценки; ручной выбор модели; [LiteLLM](../../frameworks/litellm/README.md) — шлюз вызовов, не эквивалент рекомендательной логике.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-router.md) | Проверить на синтетических данных | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий](https://github.com/FlorianBruniaux/agent-router).
- [Документация](https://github.com/FlorianBruniaux/agent-router/blob/main/README.md).
- [Разбор источника](../../../docs/sources/claude-code-ultimate-guide.md).
