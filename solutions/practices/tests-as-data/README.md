---
title: Tests as data
slug: tests-as-data
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Описание тестовых сценариев структурированными данными для общего исполнителя.
---

# Tests as data

## Что это

Описание тестовых сценариев структурированными данными для общего исполнителя. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: сопоставление поведения двух реализаций на одинаковых фикстурах. Без специализированного подхода остаётся вариант: обычные тесты в виде кода.

## Как используем

Гипотеза пилота: сопоставление поведения двух реализаций на одинаковых фикстурах. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-tests-as-data.md) | Пробовать Tests as data | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Tests as data — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 35 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
