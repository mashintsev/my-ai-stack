---
title: Mutation testing
slug: mutation-testing
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Проверка способности тестов обнаруживать искусственно внесённые изменения логики.
---

# Mutation testing

## Что это

Проверка способности тестов обнаруживать искусственно внесённые изменения логики. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: проверка качества тестов агентной разработки. Без специализированного подхода остаётся вариант: обычная оценка покрытия.

## Как используем

Гипотеза пилота: проверка качества тестов агентной разработки. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-mutation-testing.md) | Пробовать Mutation testing | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Mutation testing — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 2 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
