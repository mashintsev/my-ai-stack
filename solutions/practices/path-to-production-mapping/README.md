---
title: Path-to-production mapping
slug: path-to-production-mapping
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Картирование потока поставки и выявление очередей и задержек.
---

# Path-to-production mapping

## Что это

Картирование потока поставки и выявление очередей и задержек. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: сопоставление задержек разработки и приёмки. Без специализированного подхода остаётся вариант: измерение только времени программирования.

## Как используем

Гипотеза пилота: сопоставление задержек разработки и приёмки. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-path-to-production-mapping.md) | Пробовать Path-to-production mapping | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Path-to-production mapping — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 3 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
