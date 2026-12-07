---
title: Apple container
slug: apple-container
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/apple/container
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Изолированные Linux-контейнеры на Apple Silicon.
---

# Apple container

## Что это

Изолированные Linux-контейнеры на Apple Silicon. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: локальная среда выполнения тестов. Без специализированного подхода остаётся вариант: Lima.

## Как используем

Гипотеза пилота: локальная среда выполнения тестов. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-apple-container.md) | Пробовать Apple container | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Apple container — первоисточник](https://github.com/apple/container).
- [Thoughtworks Technology Radar, Vol. 35, позиция 88 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
