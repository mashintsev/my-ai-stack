---
title: Presidio
slug: presidio
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/data-privacy-stack/presidio
license: "MIT; официальный сайт Microsoft перенаправляет на документацию проекта"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: SDK обнаружения и анонимизации персональных данных.
---

# Presidio

## Что это

SDK обнаружения и анонимизации персональных данных. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: защитная обработка синтетического текста до передачи модели. Без специализированного подхода остаётся вариант: регулярные выражения.

## Как используем

Гипотеза пилота: защитная обработка синтетического текста до передачи модели. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-presidio.md) | Пробовать Presidio | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Presidio — первоисточник](https://github.com/data-privacy-stack/presidio).
- [Thoughtworks Technology Radar, Vol. 35, позиция 109 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
- [Документация проекта](https://data-privacy-stack.github.io/presidio/).
