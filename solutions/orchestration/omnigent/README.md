---
title: Omnigent
slug: omnigent
category: orchestration
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/omnigent-ai/omnigent
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Мета-харнес с общим управлением агентными runtime и политиками.
---

# Omnigent

## Что это

Мета-харнес с общим управлением агентными runtime и политиками. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: сравнение управления изолированными сессиями с ручным запуском. Без специализированного подхода остаётся вариант: Friday Code.

## Как используем

Гипотеза пилота: сравнение управления изолированными сессиями с ручным запуском. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-omnigent.md) | Пробовать Omnigent | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Omnigent — первоисточник](https://github.com/omnigent-ai/omnigent).
- [Thoughtworks Technology Radar, Vol. 35, позиция 66 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
