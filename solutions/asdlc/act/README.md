---
title: Act
slug: act
category: asdlc
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/nektos/act
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Локальное исполнение workflow GitHub Actions.
---

# Act

## Что это

Локальное исполнение workflow GitHub Actions. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: ранняя проверка CI. Без специализированного подхода остаётся вариант: удалённый CI.

## Как используем

Гипотеза пилота: ранняя проверка CI. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-act.md) | Пробовать Act | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Act — первоисточник](https://github.com/nektos/act).
- [Thoughtworks Technology Radar, Vol. 35, позиция 71 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
