---
title: KAITO
slug: kaito
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/kaito-project/kaito
license: "Условия отдельных компонентов требуют проверки (SPDX не определён)"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Оператор Kubernetes для размещения моделей.
---

# KAITO

## Что это

Оператор Kubernetes для размещения моделей. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: декларативное развёртывание моделей. Без специализированного подхода остаётся вариант: KServe.

## Как используем

Гипотеза пилота: декларативное развёртывание моделей. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kaito.md) | Пробовать KAITO | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [KAITO — первоисточник](https://github.com/kaito-project/kaito).
- [Thoughtworks Technology Radar, Vol. 35, позиция 63 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
