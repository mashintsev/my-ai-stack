---
title: Harness quality evaluation
slug: harness-quality-evaluation
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Регрессионная проверка детерминированных правил и вероятностных навыков харнеса.
---

# Harness quality evaluation

## Что это

Регрессионная проверка детерминированных правил и вероятностных навыков харнеса. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: проверка эффективности правил на фиксированном наборе задач. Без специализированного подхода остаётся вариант: ручная проверка инструкций.

## Как используем

Гипотеза пилота: проверка эффективности правил на фиксированном наборе задач. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-harness-quality-evaluation.md) | Пробовать Harness quality evaluation | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Harness quality evaluation — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 29 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
