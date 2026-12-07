---
title: Semantic review of AI-edited prose
slug: semantic-prose-review
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Проверка смысловых изменений в спецификациях и ADR наряду с текстовым diff.
---

# Semantic review of AI-edited prose

## Что это

Проверка смысловых изменений в спецификациях и ADR наряду с текстовым diff. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: выявление изменённых требований и критериев. Без специализированного подхода остаётся вариант: обычный текстовый diff.

## Как используем

Гипотеза пилота: выявление изменённых требований и критериев. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-semantic-prose-review.md) | Пробовать Semantic review of AI-edited prose | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Semantic review of AI-edited prose — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 34 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
