---
title: zizmor
slug: zizmor
category: asdlc
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/zizmorcore/zizmor
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Статический анализ конфигурации GitHub Actions.
---

# zizmor

## Что это

Статический анализ конфигурации GitHub Actions. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: защитная проверка CI. Без специализированного подхода остаётся вариант: ручное ревью workflow.

## Как используем

Гипотеза пилота: защитная проверка CI. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-zizmor.md) | Пробовать zizmor | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [zizmor — первоисточник](https://github.com/zizmorcore/zizmor).
- [Thoughtworks Technology Radar, Vol. 35, позиция 103 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
