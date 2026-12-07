---
title: Context profiling
slug: context-profiling
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Измерение вклада инструкций инструментов и истории в стоимость и качество контекста.
---

# Context profiling

## Что это

Измерение вклада инструкций инструментов и истории в стоимость и качество контекста. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: сравнение профилей одинаковых задач. Без специализированного подхода остаётся вариант: оценка только общего числа токенов.

## Как используем

Гипотеза пилота: сравнение профилей одинаковых задач. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-context-profiling.md) | Пробовать Context profiling | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Context profiling — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 26 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
