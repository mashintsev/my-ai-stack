---
title: Stateful guardrails
slug: stateful-guardrails
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Контроль соблюдения политики на уровне истории взаимодействия.
---

# Stateful guardrails

## Что это

Контроль соблюдения политики на уровне истории взаимодействия. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: проверка разрешённых и запрещённых сценариев на синтетических диалогах. Без специализированного подхода остаётся вариант: проверка только текущего сообщения.

## Как используем

Гипотеза пилота: проверка разрешённых и запрещённых сценариев на синтетических диалогах. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-stateful-guardrails.md) | Пробовать Stateful guardrails | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Stateful guardrails — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 20 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
