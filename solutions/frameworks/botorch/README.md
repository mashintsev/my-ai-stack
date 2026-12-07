---
title: BoTorch
slug: botorch
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/meta-pytorch/botorch
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Библиотека байесовской оптимизации на PyTorch.
---

# BoTorch

## Что это

Библиотека байесовской оптимизации на PyTorch. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: оптимизация параметров измеримого процесса. Без специализированного подхода остаётся вариант: поиск по сетке.

## Как используем

Гипотеза пилота: оптимизация параметров измеримого процесса. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-botorch.md) | Пробовать BoTorch | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [BoTorch — первоисточник](https://github.com/meta-pytorch/botorch).
- [Thoughtworks Technology Radar, Vol. 35, позиция 105 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
