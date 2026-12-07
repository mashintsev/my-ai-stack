---
title: Enterprise harness
slug: enterprise-harness
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Общий управляемый слой контекста и правил для командных агентов.
---

# Enterprise harness

## Что это

Общий управляемый слой контекста и правил для командных агентов. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: пилот ограниченного набора общих ресурсов. Без специализированного подхода остаётся вариант: полностью локальные конфигурации команд.

## Как используем

Гипотеза пилота: пилот ограниченного набора общих ресурсов. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-enterprise-harness.md) | Пробовать Enterprise harness | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Enterprise harness — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 27 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).

### Архитектурные знания

Гайд рекомендует разделять историю решений, краткие действующие инструкции и автоматизированное соблюдение инвариантов. См. [Agent-ready ADR governance](../agent-ready-adr/README.md).

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
