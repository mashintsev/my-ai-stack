---
title: Sourcebot
slug: sourcebot
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/sourcebot-dev/sourcebot
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Поиск и навигация по нескольким репозиториям.
---

# Sourcebot

## Что это

Поиск и навигация по нескольким репозиториям. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: контекст для анализа кода. Без специализированного подхода остаётся вариант: Zoekt.

## Как используем

Гипотеза пилота: контекст для анализа кода. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-sourcebot.md) | Пробовать Sourcebot | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Sourcebot — первоисточник](https://github.com/sourcebot-dev/sourcebot).
- [Thoughtworks Technology Radar, Vol. 35, позиция 85 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
