---
title: VictoriaLogs
slug: victorialogs
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/VictoriaMetrics/VictoriaLogs
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Хранилище и поиск журналов для наблюдаемости AI-инфраструктуры.
---

# VictoriaLogs

## Что это

Хранилище и поиск журналов для наблюдаемости AI-инфраструктуры. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: централизованный поиск логов. Без специализированного подхода остаётся вариант: существующий сбор логов.

## Как используем

Гипотеза пилота: централизованный поиск логов. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-victorialogs.md) | Пробовать VictoriaLogs | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [VictoriaLogs — первоисточник](https://github.com/VictoriaMetrics/VictoriaLogs).
- [Thoughtworks Technology Radar, Vol. 35, позиция 56 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
