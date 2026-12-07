---
title: Timefold Solver
slug: timefold-solver
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/TimefoldAI/timefold-solver
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Движок оптимизации ограничений на JVM.
---

# Timefold Solver

## Что это

Движок оптимизации ограничений на JVM. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: детерминированное планирование вместо LLM. Без специализированного подхода остаётся вариант: ручные алгоритмы.

## Как используем

Гипотеза пилота: детерминированное планирование вместо LLM. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-timefold-solver.md) | Пробовать Timefold Solver | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Timefold Solver — первоисточник](https://github.com/TimefoldAI/timefold-solver).
- [Thoughtworks Technology Radar, Vol. 35, позиция 86 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
