---
title: Apple Core AI
slug: apple-core-ai
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://developer.apple.com/documentation/coreai
license: "Условия Apple SDK; проверить перед использованием"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Фреймворк для исполнения моделей на устройствах Apple.
---

# Apple Core AI

## Что это

Фреймворк для исполнения моделей на устройствах Apple. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: проверка локального вывода на синтетических данных. Без специализированного подхода остаётся вариант: удалённый inference API.

## Как используем

Гипотеза пилота: проверка локального вывода на синтетических данных. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-apple-core-ai.md) | Пробовать Apple Core AI | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Apple Core AI — первоисточник](https://developer.apple.com/documentation/coreai).
- [Thoughtworks Technology Radar, Vol. 35, позиция 111 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
