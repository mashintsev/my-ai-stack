---
title: Эталонное приложение для coding agents
slug: reference-application-anchoring
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Использование актуального работоспособного приложения как образца для генерации.
---

# Эталонное приложение для coding agents

## Что это

Использование актуального работоспособного приложения как образца для генерации. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: проверка соответствия результата проверенным соглашениям. Без специализированного подхода остаётся вариант: статические шаблоны.

## Как используем

Гипотеза пилота: проверка соответствия результата проверенным соглашениям. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-reference-application-anchoring.md) | Пробовать Эталонное приложение для coding agents | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Эталонное приложение для coding agents — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 9 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
