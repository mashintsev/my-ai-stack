---
title: Изоляция агентов
slug: agent-sandboxing
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Ограничение доступа агентного процесса к ресурсам по принципу наименьших привилегий.
---

# Изоляция агентов

## Что это

Ограничение доступа агентного процесса к ресурсам по принципу наименьших привилегий. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: проверка изоляции на синтетических задачах. Без специализированного подхода остаётся вариант: контейнеры и ручное ограничение разрешений.

## Как используем

Гипотеза пилота: проверка изоляции на синтетических задачах. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-sandboxing.md) | Пробовать Изоляция агентов | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Изоляция агентов — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 1 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
